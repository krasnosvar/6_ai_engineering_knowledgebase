import json
import math

ALLOWED_LABELS = ("database", "network", "access", "unknown")


def parse_ticket(raw):
    # Слой 1: это вообще JSON? json.JSONDecodeError - подкласс ValueError.
    obj = json.loads(raw)

    # Слой 2: словарь ровно с двумя ожидаемыми ключами.
    if not isinstance(obj, dict) or set(obj) != {"ticket_id", "label"}:
        raise ValueError("Ожидаются ровно поля ticket_id и label")

    # Слой 3: типы и допустимые значения полей.
    if not isinstance(obj["ticket_id"], str) or not obj["ticket_id"]:
        raise ValueError("Поле ticket_id должно быть непустой строкой")
    if obj["label"] not in ALLOWED_LABELS:
        raise ValueError("Недопустимая категория label")

    return obj


def remaining_tokens(limit, input_tokens, reserved_output):
    for value in (limit, input_tokens, reserved_output):
        if type(value) is not int or value < 0:
            raise ValueError("Нужны неотрицательные целые числа")

    result = limit - input_tokens - reserved_output
    if result < 0:
        raise ValueError("Бюджет окна контекста превышен")
    return result


PRICE_KEYS = {"input", "cached_input", "output"}


def call_cost(input_tokens, output_tokens, cached_tokens, prices):
    for value in (input_tokens, output_tokens, cached_tokens):
        if type(value) is not int or value < 0:
            raise ValueError("Число токенов должно быть неотрицательным целым")
    if cached_tokens > input_tokens:
        raise ValueError("Закэшированных токенов не может быть больше входных")

    if not isinstance(prices, dict) or set(prices) != PRICE_KEYS:
        raise ValueError("Нужны ключи цен input, cached_input и output")
    for price in prices.values():
        if (type(price) not in (int, float) or price < 0
                or not math.isfinite(price)):
            raise ValueError("Цена должна быть конечным неотрицательным числом")

    fresh = input_tokens - cached_tokens
    return (fresh * prices["input"]
            + cached_tokens * prices["cached_input"]
            + output_tokens * prices["output"]) / 1_000_000


def wrap_untrusted(text, tag):
    if not isinstance(text, str):
        raise ValueError("Текст должен быть строкой")
    if not isinstance(tag, str) or not tag or not (
            tag.isascii() and tag.isalpha() and tag.islower()):
        raise ValueError("Имя тега должно состоять из строчных латинских букв")

    closing = f"</{tag}>"
    safe = text.replace(closing, f"</ {tag}>")
    return f"<{tag}>\n{safe}\n{closing}"


def weights_memory_gb(params, bits):
    for value in (params, bits):
        if type(value) is not int or value <= 0:
            raise ValueError("Нужны положительные целые числа")
    return params * bits / 8 / 10**9
