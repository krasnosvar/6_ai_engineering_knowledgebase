import numpy as np  # пригодится в ivf_candidates


def authorized_topk(rows, tenant, k):
    """Отфильтровать доступные tenant/public строки и вернуть top-k ID."""
    raise NotImplementedError("TODO: фильтрация прав доступа до выбора top-k")


def rrf(rankings, k=60):
    """Объединить список рейтингов по формуле Reciprocal Rank Fusion."""
    raise NotImplementedError("TODO: объединение рангов RRF")


def mrr(rankings, relevant_sets):
    """Посчитать Mean Reciprocal Rank по выдачам и множествам нужных ID."""
    raise NotImplementedError("TODO: средний обратный ранг первого ответа")


def ann_recall_at_k(approx_ids, exact_ids, k):
    """Вернуть долю точных top-k ID, найденных приближённым поиском ANN."""
    raise NotImplementedError("TODO: полнота ANN относительно точного поиска")


def ivf_candidates(query, centers, cell, n_probe):
    """Вернуть отсортированные индексы документов из n_probe ближайших ячеек."""
    raise NotImplementedError("TODO: отбор кандидатов индекса IVF")
