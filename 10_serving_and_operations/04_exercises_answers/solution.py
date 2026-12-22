import math
import re


def kv_bytes(layers, batch, tokens, kv_heads, head_dim, bytes_per_value):
    dims = (layers, batch, tokens, kv_heads, head_dim, bytes_per_value)
    for d in dims:
        if type(d) is not int or d < 1:
            raise ValueError("Все размеры KV cache должны быть целыми >= 1")
    return 2 * math.prod(dims)


def paged_unused_slots(lengths, block_size):
    """Число выделенных, но незанятых позиций при страничном KV cache."""
    if not isinstance(lengths, list):
        raise ValueError("Нужен список длин запросов")
    if type(block_size) is not int or block_size < 1:
        raise ValueError("Размер блока должен быть положительным целым")
    unused = 0
    for n in lengths:
        if type(n) is not int or n < 1:
            raise ValueError("Каждая длина должна быть положительным целым")
        blocks = math.ceil(n / block_size)
        unused += blocks * block_size - n
    return unused


def nearest_rank(values, p):
    if not values or not (0 < p <= 1):
        raise ValueError("Нужен непустой список и доля p в (0, 1]")
    for v in values:
        if type(v) is bool or not math.isfinite(v) or v < 0:
            raise ValueError("Задержки должны быть конечными числами >= 0")

    ordered = sorted(values)
    rank = math.ceil(p * len(values))
    return ordered[rank - 1]


def span_tree_summary(spans):
    """Возвращает {id: (total, self)}: полное и собственное время span."""
    if not isinstance(spans, list):
        raise ValueError("Ожидается список кортежей span")
    by_id = {}
    for s in spans:
        if not isinstance(s, tuple) or len(s) != 4:
            raise ValueError("Каждый span должен быть кортежем из 4 полей")
        sid, parent, start, end = s
        if sid in by_id:
            raise ValueError(f"Повтор идентификатора span: {sid}")
        if type(start) is not int or type(end) is not int:
            raise ValueError(f"Время span должно быть целым: {sid}")
        if not 0 <= start <= end:
            raise ValueError(f"Некорректный интервал времени: {sid}")
        by_id[sid] = s

    children_ms = {sid: 0 for sid in by_id}
    for sid, parent, start, end in spans:
        if parent is None:
            continue
        if parent == sid or parent not in by_id:
            raise ValueError(f"Неизвестный родитель у span: {sid}")
        _, _, p_start, p_end = by_id[parent]
        if start < p_start or end > p_end:
            raise ValueError(f"Интервал span вне родителя: {sid}")
        children_ms[parent] += end - start

    summary = {}
    for sid, _, start, end in spans:
        total = end - start
        own = total - children_ms[sid]
        if own < 0:
            raise ValueError(f"Пересечение дочерних spans внутри {sid}")
        summary[sid] = (total, own)
    return summary


API_KEY = re.compile(r"\bsk-[A-Za-z0-9_-]+")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def redact(text):
    """Маскирует ключи вида sk-... и адреса почты до записи в trace."""
    if not isinstance(text, str):
        raise ValueError("Вход должен быть строкой")
    text = API_KEY.sub("sk-***", text)
    return EMAIL.sub("<email>", text)
