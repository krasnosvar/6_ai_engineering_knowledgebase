"""Метрики ранжирования для упражнения трека RecSys."""


def precision_at_k(recommended: list[str], relevant: set[str], k: int) -> float:
    raise NotImplementedError("TODO: реализуй Precision@K")


def recall_at_k(recommended: list[str], relevant: set[str], k: int) -> float:
    raise NotImplementedError("TODO: реализуй Recall@K")


def average_precision_at_k(
    recommended: list[str], relevant: set[str], k: int
) -> float:
    raise NotImplementedError("TODO: реализуй MAP@K для одного пользователя")


def ndcg_at_k(recommended: list[str], relevant: set[str], k: int) -> float:
    raise NotImplementedError("TODO: реализуй NDCG@K")
