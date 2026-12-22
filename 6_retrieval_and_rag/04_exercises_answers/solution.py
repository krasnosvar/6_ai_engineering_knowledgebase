import numpy as np


def authorized_topk(rows, tenant, k):
    if type(k) is not int or k < 1:
        raise ValueError("Параметр k должен быть положительным целым")

    # Сначала права доступа, потом top-k: иначе чужие документы вытеснят свои.
    visible = [r for r in rows if r["tenant"] in ("public", tenant)]
    ordered = sorted(visible, key=lambda r: (-r["score"], r["id"]))
    return [row["id"] for row in ordered[:k]]


def rrf(rankings, k=60):
    if type(k) is bool or k <= 0:
        raise ValueError("Константа k должна быть больше 0")
    result = {}
    for ranking in rankings:
        if len(set(ranking)) != len(ranking):
            raise ValueError("Повтор ID внутри одного рейтинга")
        for rank, doc in enumerate(ranking, 1):
            result[doc] = result.get(doc, 0) + 1 / (k + rank)
    return result


def mrr(rankings, relevant_sets):
    """Средний обратный ранг первого релевантного документа по запросам."""
    if not rankings or len(rankings) != len(relevant_sets):
        raise ValueError("Нужны непустые списки одинаковой длины")
    total = 0.0
    for ranking, rel in zip(rankings, relevant_sets):
        rel_set = set(rel)
        if not rel_set:
            raise ValueError("Для MRR у каждого запроса нужен эталон")
        if len(set(ranking)) != len(ranking):
            raise ValueError("Повтор ID в выдаче запроса")
        for rank, doc_id in enumerate(ranking, 1):
            if doc_id in rel_set:
                total += 1.0 / rank
                break
    return total / len(rankings)


def ann_recall_at_k(approx_ids, exact_ids, k):
    """Доля настоящих top-k (точный перебор), которую вернул ANN."""
    if type(k) is not int or k < 1:
        raise ValueError("Параметр k должен быть положительным целым")
    if len(exact_ids) < k:
        raise ValueError("В exact_ids должно быть не меньше k элементов")
    for ids in (approx_ids, exact_ids):
        if len(set(ids)) != len(ids):
            raise ValueError("Повтор ID в выдаче")
    found = set(approx_ids[:k]) & set(exact_ids[:k])
    return len(found) / k


def ivf_candidates(query, centers, cell, n_probe):
    """ID документов из n_probe ячеек, чьи центры ближе всего к запросу."""
    query = np.asarray(query, dtype=float)
    centers = np.asarray(centers, dtype=float)
    cell = np.asarray(cell)
    if centers.ndim != 2 or query.shape != (centers.shape[1],):
        raise ValueError("Длина запроса должна совпадать с длиной центра")
    n_cells = centers.shape[0]
    if type(n_probe) is not int or not 1 <= n_probe <= n_cells:
        raise ValueError("n_probe должен быть целым от 1 до числа ячеек")
    if (cell.ndim != 1 or (cell.size and
            (not np.issubdtype(cell.dtype, np.integer)
             or cell.min() < 0 or cell.max() >= n_cells))):
        raise ValueError("В cell должны быть целые индексы существующих ячеек")

    scores = centers @ query
    near = np.argsort(-scores, kind="stable")[:n_probe]
    return np.flatnonzero(np.isin(cell, near)).tolist()
