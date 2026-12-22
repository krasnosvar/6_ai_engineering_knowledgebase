"""Эталонные top-K метрики для упражнения RecSys."""
import math


def _validate(recommended: list[str], relevant: set[str], k: int) -> None:
    if not recommended:
        raise ValueError("Список рекомендаций не должен быть пустым")
    if k <= 0:
        raise ValueError("K должен быть положительным")
    if len(recommended) != len(set(recommended)):
        raise ValueError("Список не должен содержать повторы")
    if not isinstance(relevant, set):
        raise ValueError("relevant должен быть множеством ID")


def precision_at_k(recommended: list[str], relevant: set[str], k: int) -> float:
    _validate(recommended, relevant, k)
    return len(set(recommended[:k]) & relevant) / k


def recall_at_k(recommended: list[str], relevant: set[str], k: int) -> float:
    _validate(recommended, relevant, k)
    if not relevant:
        return 0.0
    return len(set(recommended[:k]) & relevant) / len(relevant)


def average_precision_at_k(
    recommended: list[str], relevant: set[str], k: int
) -> float:
    _validate(recommended, relevant, k)
    if not relevant:
        return 0.0
    hits = 0
    total = 0.0
    for position, item in enumerate(recommended[:k], start=1):
        if item in relevant:
            hits += 1
            total += hits / position
    return total / min(len(relevant), k)


def ndcg_at_k(recommended: list[str], relevant: set[str], k: int) -> float:
    _validate(recommended, relevant, k)
    if not relevant:
        return 0.0
    dcg = sum(
        1 / math.log2(position + 1)
        for position, item in enumerate(recommended[:k], start=1)
        if item in relevant
    )
    ideal_count = min(len(relevant), k)
    idcg = sum(
        1 / math.log2(position + 1)
        for position in range(1, ideal_count + 1)
    )
    return dcg / idcg
