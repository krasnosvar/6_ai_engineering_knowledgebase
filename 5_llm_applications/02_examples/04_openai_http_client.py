"""Учебный HTTP-клиент к OpenAI-совместимому endpoint (/v1/chat/completions).

Поднимает локальный стенд на 127.0.0.1 со свободным портом: первый запрос
получает 429 (лимит частоты), повтор проходит и возвращает JSON + usage.
Внешняя сеть, ключи и веса моделей не требуются.
"""
import json
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ALLOWED_LABELS = ("database", "network", "access", "unknown")
PRICES = {"input": 1.00, "cached_input": 0.10, "output": 4.00}


def make_mock_server():
    """Локальный сервер, имитирующий один сбой 429 и затем успешный ответ."""
    state = {"calls": 0}

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt, *args):
            return  # не засоряем вывод служебным журналом HTTPServer

        def do_POST(self):
            if self.path != "/v1/chat/completions":
                self.send_response(404)
                self.end_headers()
                return
            length = int(self.headers.get("Content-Length", "0"))
            _ = json.loads(self.rfile.read(length).decode("utf-8"))
            state["calls"] += 1
            if state["calls"] == 1:
                body = json.dumps({"error": "rate_limit"}).encode("utf-8")
                self.send_response(429)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(body)
                return

            payload = {
                "id": "chatcmpl-demo-1",
                "model": "local-mock",
                "choices": [{
                    "message": {
                        "role": "assistant",
                        "content": '{"ticket_id": "t7", "label": "access"}',
                    },
                    "finish_reason": "stop",
                }],
                "usage": {
                    "prompt_tokens": 1200,
                    "prompt_tokens_details": {"cached_tokens": 1000},
                    "completion_tokens": 20,
                    "total_tokens": 1220,
                },
            }
            body = json.dumps(payload).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)

    return ThreadingHTTPServer(("127.0.0.1", 0), Handler), state


def call_chat_api(url, messages, timeout_sec=3.0, max_attempts=3):
    """Отправляет POST /v1/chat/completions с повтором при 429 и 5xx."""
    req_body = json.dumps({
        "model": "local-mock",
        "messages": messages,
        "max_tokens": 64,
        "temperature": 0,
    }).encode("utf-8")

    for attempt in range(1, max_attempts + 1):
        req = urllib.request.Request(
            url,
            data=req_body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
                return json.loads(resp.read().decode("utf-8")), attempt
        except urllib.error.HTTPError as exc:
            # 429 и 5xx повторяем; ошибки клиента вроде 400/401 не повторяем.
            if exc.code in (429, 500, 502, 503, 504) and attempt < max_attempts:
                continue
            raise
    raise RuntimeError("Попытки исчерпаны")


def parse_and_cost(response, expected_id):
    """Проверяет JSON-контракт ответа и считает цену по полю usage."""
    choice = response["choices"][0]
    if choice.get("finish_reason") == "length":
        raise ValueError("Ответ оборван по лимиту max_tokens")
    parsed = json.loads(choice["message"]["content"])
    if not isinstance(parsed, dict) or set(parsed) != {"ticket_id", "label"}:
        raise ValueError("Нарушен набор полей JSON")
    # Даже верное решение нельзя записывать в чужую заявку.
    if parsed["ticket_id"] != expected_id:
        raise ValueError("Ответ относится к другой заявке")
    if parsed["label"] not in ALLOWED_LABELS:
        raise ValueError("Неизвестная категория")

    usage = response["usage"]
    inp = usage["prompt_tokens"]
    cached = usage.get("prompt_tokens_details", {}).get("cached_tokens", 0)
    out = usage["completion_tokens"]
    # Из общего входа вычитаем уже учтённые токены со скидкой.
    cost = ((inp - cached) * PRICES["input"]
            + cached * PRICES["cached_input"]
            + out * PRICES["output"]) / 1_000_000
    return parsed, cost


def main():
    server, state = make_mock_server()
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = f"http://127.0.0.1:{server.server_port}/v1/chat/completions"
        messages = [
            {"role": "system", "content": "Верни JSON с ticket_id и label."},
            {"role": "user",
             "content": "t7: <ticket>Не подходит пароль</ticket>"},
        ]
        raw_resp, attempts = call_chat_api(url, messages)
        parsed, cost = parse_and_cost(raw_resp, "t7")
        assert abs(cost - 0.000380) < 1e-12
        assert attempts == 2 and state["calls"] == 2
        assert parsed == {"ticket_id": "t7", "label": "access"}
        print(f"успех с попытки {attempts}: {parsed}, цена вызова ${cost:.6f}")
    finally:
        server.shutdown()


if __name__ == "__main__":
    main()
