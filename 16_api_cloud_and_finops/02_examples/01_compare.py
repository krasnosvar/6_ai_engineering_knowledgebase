"""Один текстовый запрос. Без --allow-paid нет сети и чтения ключей."""
import argparse
from datetime import date
from decimal import Decimal
from http.client import HTTPSConnection
import json
import os
import re
from time import perf_counter

PROMPT = "Ticket: I forgot my password. Reply only ACCESS or PAYMENT."
LIMIT = 96
HOSTS = {
    "openai": ("api.openai.com", "OPENAI_API_KEY"),
    "anthropic": ("api.anthropic.com", "ANTHROPIC_API_KEY"),
    "google": ("generativelanguage.googleapis.com", "GEMINI_API_KEY"),
}


def payload(provider, model):
    if not re.fullmatch(r"[a-zA-Z0-9._-]{1,100}", model):
        raise ValueError("Проверьте идентификатор модели")
    if provider == "openai":
        return "/v1/responses", {
            "model": model, "input": PROMPT, "store": False,
            "max_output_tokens": LIMIT,
        }
    if provider == "anthropic":
        return "/v1/messages", {
            "model": model, "max_tokens": LIMIT,
            "messages": [{"role": "user", "content": PROMPT}],
        }
    return f"/v1beta/models/{model}:generateContent", {
        "contents": [{"parts": [{"text": PROMPT}]}],
        "generationConfig": {"maxOutputTokens": LIMIT},
    }


def usage(provider, result):
    if provider == "openai":
        u = result["usage"]
        text = "".join(c["text"] for m in result["output"]
                       if m["type"] == "message" for c in m["content"]
                       if c["type"] == "output_text")
        return u["input_tokens"], u["output_tokens"], text
    if provider == "anthropic":
        u = result["usage"]
        text = "".join(c["text"] for c in result["content"]
                       if c["type"] == "text")
        return u["input_tokens"], u["output_tokens"], text
    u = result["usageMetadata"]
    parts = result["candidates"][0]["content"]["parts"]
    return (u["promptTokenCount"], u["totalTokenCount"]-u["promptTokenCount"],
            "".join(c.get("text", "") for c in parts if not c.get("thought")))


def estimate(rates, inputs=512, outputs=LIMIT):
    if any(not r.is_finite() or not 0 < r <= 1000 for r in rates):
        raise ValueError("Нужны положительные ставки до 1000 USD за миллион")
    return (rates[0]*inputs + rates[1]*outputs) / 1_000_000


def send(provider, path, body):
    host, env = HOSTS[provider]
    key = os.environ[env]
    headers = {"Content-Type": "application/json"}
    if provider == "openai":
        headers["Authorization"] = "Bearer " + key
    elif provider == "anthropic":
        headers.update({"x-api-key": key, "anthropic-version": "2023-06-01"})
    else:
        headers["x-goog-api-key"] = key
    conn = HTTPSConnection(host, timeout=20)
    try:
        conn.request("POST", path, json.dumps(body), headers)
        response = conn.getresponse()
        if response.status != 200:
            raise SystemExit(f"HTTP {response.status}. Проверьте биллинг.")
        return json.loads(response.read(65536))
    finally:
        conn.close()


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("provider", choices=HOSTS, nargs="?", default="openai")
    parser.add_argument("--model")
    parser.add_argument("--rates", type=Decimal, nargs=2, metavar=("IN", "OUT"))
    parser.add_argument("--checked", help="Дата сверки цены YYYY-MM-DD")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--allow-paid", action="store_true")
    mode.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    if args.allow_paid and not (args.rates and args.model and
                                args.checked == date.today().isoformat()):
        parser.error("Для оплаты нужны модель, обе ставки и сегодняшняя дата")
    path, body = payload(args.provider, args.model or "demo")
    rates = args.rates or (Decimal(1), Decimal(4))
    price = estimate(rates)
    print("Оценка USD" if args.rates else "Учебные USD", price, path, body)
    if price > Decimal("0.05"):
        parser.error("Оценка превышает 0.05 USD")
    if not args.allow_paid:
        return
    start = perf_counter()
    try:
        result = send(args.provider, path, body)
        inp, out, label = usage(args.provider, result)
    except Exception:
        raise SystemExit("Сбой. Перед повтором сверьте журнал и счёт.") from None
    print("Секунды", round(perf_counter()-start, 3), "usage", inp, out,
          "USD по ставкам", estimate(rates, inp, out),
          # PAYMENT подходит по форме, но пароль относится к доступу.
          "формат", label.strip() in {"ACCESS", "PAYMENT"},
          "верный ответ", label.strip() == "ACCESS")


if __name__ == "__main__":
    main()
