"""Two-tower retrieval, pointwise ranking and top-K metrics on CPU."""
import numpy as np
import torch
from sklearn.linear_model import LogisticRegression


def ranking_metrics(
    order: list[int], relevant: set[int], k: int
) -> tuple[float, ...]:
    top = order[:k]
    hits = [int(item in relevant) for item in top]
    precision = sum(hits) / k
    recall = sum(hits) / max(1, len(relevant))
    precisions = [
        sum(hits[:position]) / position
        for position, hit in enumerate(hits, start=1)
        if hit
    ]
    average_precision = sum(precisions) / max(1, min(len(relevant), k))
    dcg = sum(hit / np.log2(position + 1)
              for position, hit in enumerate(hits, start=1))
    ideal_hits = [1] * min(len(relevant), k)
    idcg = sum(hit / np.log2(position + 1)
               for position, hit in enumerate(ideal_hits, start=1))
    return precision, recall, average_precision, dcg / max(idcg, 1e-12)


def main() -> None:
    torch.manual_seed(4)
    rng = np.random.default_rng(4)
    user_count, item_count, dimension = 6, 10, 8
    positives = [(u, (2 * u) % item_count) for u in range(user_count)]
    positives += [(u, (2 * u + 1) % item_count) for u in range(user_count)]
    seen = {u: {i for user, i in positives if user == u}
            for u in range(user_count)}

    user_tower = torch.nn.Embedding(user_count, dimension)
    item_tower = torch.nn.Embedding(item_count, dimension)
    optimizer = torch.optim.Adam(
        list(user_tower.parameters()) + list(item_tower.parameters()), lr=0.04
    )
    user_ids = torch.tensor([u for u, _ in positives])
    item_ids = torch.tensor([i for _, i in positives])
    for _ in range(180):
        negatives = []
        for user, _ in positives:
            negative = int(rng.integers(item_count))
            while negative in seen[user]:
                negative = int(rng.integers(item_count))
            negatives.append(negative)
        neg_ids = torch.tensor(negatives)
        pos_score = (user_tower(user_ids) * item_tower(item_ids)).sum(1)
        neg_score = (user_tower(user_ids) * item_tower(neg_ids)).sum(1)
        loss = torch.nn.functional.softplus(neg_score - pos_score).mean()
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

    user_vectors = user_tower.weight.detach().numpy()
    item_vectors = item_tower.weight.detach().numpy()
    retrieval = user_vectors @ item_vectors.T
    pop = np.bincount([item for _, item in positives], minlength=item_count)
    category = np.arange(item_count) // 2

    # Более поздние показы. Векторы заморожены до появления этих меток.
    features = []
    labels = []
    for user in range(user_count):
        click = (2 * user + 2) % item_count
        for item in range(item_count):
            if item not in seen[user]:
                features.append([retrieval[user, item], pop[item]])
                labels.append(int(item == click))
        seen[user].add(click)
    ranker = LogisticRegression(random_state=4).fit(features, labels)

    # Последнее окно используем только для измерения.
    held_out = {(u, (2 * u + 3) % item_count) for u in range(user_count)}
    recalls = []
    metrics = []
    recommended_items = []
    diversity_scores = []
    for user in range(user_count):
        candidates = [i for i in range(item_count) if i not in seen[user]]
        candidates.sort(key=lambda i: retrieval[user, i], reverse=True)
        candidates = candidates[:5]
        ranked_features = [[retrieval[user, i], pop[i]] for i in candidates]
        scores = ranker.predict_proba(ranked_features)[:, 1]
        order = [candidates[index] for index in np.argsort(scores)[::-1]]
        relevant = {item for u, item in held_out if u == user}
        assert relevant.isdisjoint(seen[user])
        recalls.append(ranking_metrics(candidates, relevant, 5)[1])
        metrics.append(ranking_metrics(order, relevant, 3))
        recommended_items.extend(order[:3])
        pairs = [
            (order[a], order[b])
            for a in range(3)
            for b in range(a + 1, 3)
        ]
        diversity_scores.append(
            sum(category[left] != category[right] for left, right in pairs)
            / len(pairs)
        )
    means = np.mean(metrics, axis=0)
    print("Candidate Recall@5:", round(float(np.mean(recalls)), 2))
    assert means[1] <= np.mean(recalls)
    coverage = len(set(recommended_items)) / item_count
    print(
        "Precision@3 Recall@3 MAP@3 NDCG@3:",
        " ".join(f"{value:.2f}" for value in means),
    )
    print(f"Catalog coverage@3: {coverage:.2f}")
    print(f"Mean category diversity@3: {np.mean(diversity_scores):.2f}")
    mean_exposure = np.mean([pop[item] for item in recommended_items])
    print(f"Mean recommended item popularity: {mean_exposure:.2f}")
    print("Synthetic holdout: not an online experiment.")


if __name__ == "__main__":
    main()
