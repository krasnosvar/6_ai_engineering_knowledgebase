import math


def softmax(values):
    """Устойчивый softmax для непустого списка конечных оценок."""
    if not values:
        raise ValueError("Нужен непустой список конечных оценок")
    for v in values:
        if type(v) is bool or not isinstance(v, (int, float)):
            raise ValueError("Оценки должны быть числами")
        if not math.isfinite(v):
            raise ValueError("Нужны конечные оценки без inf и NaN")

    top = max(values)
    exps = [math.exp(v - top) for v in values]
    total = sum(exps)
    return [e / total for e in exps]


def causal_allowed(length):
    """Квадратная таблица bool: True там, где j <= i (себя и прошлое видно)."""
    if type(length) is not int or length < 1:
        raise ValueError("Длина должна быть положительным целым числом")

    rows = []
    for i in range(length):
        rows.append([j <= i for j in range(length)])
    return rows


def causal_attention_weights(scores):
    """Веса причинного attention по квадратной таблице сырых оценок scores."""
    if not isinstance(scores, list) or not scores:
        raise ValueError("Нужна непустая квадратная таблица оценок")
    n = len(scores)
    allowed = causal_allowed(n)
    weights = []
    for i, row in enumerate(scores):
        if not isinstance(row, list) or len(row) != n:
            raise ValueError("Таблица оценок должна быть квадратной")
        # Проверяем конечность всех входных оценок через softmax всей строки,
        # а затем считаем доли только по разрешённому префиксу 0..i.
        for v in row:
            if (type(v) is bool or not isinstance(v, (int, float))
                    or not math.isfinite(v)):
                raise ValueError("Оценки в таблице должны быть конечными")
        prefix = [row[j] for j in range(n) if allowed[i][j]]
        probs = softmax(prefix)
        weights.append(probs + [0.0] * (n - len(probs)))
    return weights
