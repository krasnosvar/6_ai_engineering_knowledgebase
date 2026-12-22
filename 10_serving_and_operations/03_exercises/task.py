def kv_bytes(layers, batch, tokens, kv_heads, head_dim, bytes_per_value):
    """Посчитать объём памяти под ключи и значения KV cache в байтах."""
    raise NotImplementedError("TODO: объём памяти KV cache в байтах")


def paged_unused_slots(lengths, block_size):
    """Посчитать сумму пустующих позиций внутри страниц PagedAttention."""
    raise NotImplementedError("TODO: неиспользованные позиции в блоках кэша")


def nearest_rank(values, p):
    """Вернуть квантиль уровня p по правилу nearest rank без порчи входа."""
    raise NotImplementedError("TODO: квантиль задержки по nearest rank")


def span_tree_summary(spans):
    """Вернуть словарь {id: (total_ms, self_ms)} для дерева spans."""
    raise NotImplementedError("TODO: полное и собственное время каждого span")


def redact(text):
    """Замаскировать ключи API вида sk-... и адреса электронной почты."""
    raise NotImplementedError("TODO: маскирование ключей API и почты в тексте")
