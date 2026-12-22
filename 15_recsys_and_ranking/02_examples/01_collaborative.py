"""Популярность и BPR-факторизация на игрушечных событиях."""
import numpy as np


def recall_at_k(recommended: list[int], relevant: set[int], k: int) -> float:
    if not relevant:
        return 0.0
    return len(set(recommended[:k]) & relevant) / len(relevant)


def main() -> None:
    rng = np.random.default_rng(7)
    user_count, item_count, rank = 5, 8, 4
    train = [
        (0, 0), (0, 1), (0, 2), (1, 0), (1, 2), (1, 3),
        (2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (3, 6),
        (4, 0), (4, 6),
    ]
    genres = np.eye(4)[[0, 0, 1, 1, 2, 2, 3, 3]]
    seen = {u: {i for user, i in train if user == u}
            for u in range(user_count)}
    popularity = np.bincount([i for _, i in train], minlength=item_count)

    user_vectors = rng.normal(0, 0.1, (user_count, rank))
    item_vectors = rng.normal(0, 0.1, (item_count, rank))
    for _ in range(1500):
        user, positive = train[rng.integers(len(train))]
        negative = int(rng.integers(item_count))
        while negative in seen[user]:
            negative = int(rng.integers(item_count))
        # Все три поправки считаем по векторам до обновления.
        user_vector = user_vectors[user].copy()
        positive_vector = item_vectors[positive].copy()
        negative_vector = item_vectors[negative].copy()
        difference = user_vector @ (positive_vector - negative_vector)
        # При равных оценках разность нулевая и множитель равен 1/2.
        # Чем увереннее выбранный товар обходит другой, тем меньше шаг.
        # clip ограничивает аргумент экспоненты, 0.01 сдерживает рост весов.
        gradient = 1 / (1 + np.exp(np.clip(difference, -30, 30)))
        user_vectors[user] += 0.04 * (
            gradient * (positive_vector - negative_vector)
            - 0.01 * user_vector
        )
        item_vectors[positive] += 0.04 * (
            gradient * user_vector - 0.01 * positive_vector
        )
        item_vectors[negative] += 0.04 * (
            -gradient * user_vector - 0.01 * negative_vector
        )

    scores = user_vectors @ item_vectors.T
    pop_scores = np.broadcast_to(popularity, scores.shape)
    content_scores = np.zeros_like(scores)
    for user in range(user_count):
        profile = genres[list(seen[user])].mean(axis=0)
        profile_norm = np.linalg.norm(profile)
        item_norms = np.linalg.norm(genres, axis=1)
        content_scores[user] = (genres @ profile) / (
            item_norms * profile_norm + 1e-12
        )
    mf_recall = []
    pop_recall = []
    content_recall = []
    held_out = {0: 3, 1: 1, 2: 6, 3: 7, 4: 7}
    for user, target in held_out.items():
        assert target not in seen[user]
        candidates = [i for i in range(item_count) if i not in seen[user]]
        mf_top = sorted(candidates, key=lambda i: scores[user, i], reverse=True)
        pop_top = sorted(
            candidates, key=lambda i: pop_scores[user, i], reverse=True
        )
        content_top = sorted(
            candidates, key=lambda i: content_scores[user, i], reverse=True
        )
        mf_recall.append(recall_at_k(mf_top, {target}, 3))
        pop_recall.append(recall_at_k(pop_top, {target}, 3))
        content_recall.append(recall_at_k(content_top, {target}, 3))
    print(f"Recall@3 popularity: {np.mean(pop_recall):.2f}")
    print(f"Recall@3 content similarity: {np.mean(content_recall):.2f}")
    print(f"Recall@3 BPR factorization: {np.mean(mf_recall):.2f}")
    print("Toy data only: compare the pipeline, not product quality.")


if __name__ == "__main__":
    main()
