"""Синтетический churn: baseline против CatBoost на едином holdout."""
from __future__ import annotations

import numpy as np
from catboost import CatBoostClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.model_selection import train_test_split


def main() -> None:
    rng = np.random.default_rng(17)
    n = 600
    age = rng.integers(18, 75, n)
    months = rng.integers(1, 60, n)
    spend = rng.normal(60, 20, n).clip(5, 150)
    plan = rng.choice(["basic", "plus", "pro"], n, p=[.55, .3, .15])
    # Чем больше расходы, тем выше заданный риск. Долгий стаж его
    # снижает. Возраст специально не участвует в генерации ответа.
    logit = -2 + .045 * (spend - 60) - .035 * months + (plan == "basic")
    churn = (rng.random(n) < 1 / (1 + np.exp(-logit))).astype(int)
    x = [
        [int(a), int(m), float(s), str(p)]
        for a, m, s, p in zip(age, months, spend, plan, strict=True)
    ]
    # Делим номера клиентов один раз для обеих моделей. stratify
    # сохраняет примерно одинаковую долю ушедших в каждой части.
    idx_train, idx_test = train_test_split(
        np.arange(n), test_size=.25, stratify=churn, random_state=17
    )
    train_x = [x[i] for i in idx_train]
    test_x = [x[i] for i in idx_test]
    y_train, y_test = churn[idx_train], churn[idx_test]

    models = {
        "most_frequent": DummyClassifier(strategy="most_frequent"),
        "catboost": CatBoostClassifier(
            allow_writing_files=False,
            iterations=120, depth=5, learning_rate=.08,
            verbose=False, random_seed=17, thread_count=2,
        ),
    }
    for name, model in models.items():
        if name == "catboost":
            model.fit(train_x, y_train, cat_features=[3])
            probability = model.predict_proba(test_x)[:, 1]
        else:
            model.fit(np.column_stack([age[idx_train], months[idx_train],
                                       spend[idx_train]]), y_train)
            probability = model.predict_proba(
                np.column_stack([age[idx_test], months[idx_test],
                                 spend[idx_test]])
            )[:, 1]
        print(
            f"{name}: ROC AUC={roc_auc_score(y_test, probability):.3f}, "
            f"AP={average_precision_score(y_test, probability):.3f}"
        )


if __name__ == "__main__":
    main()
