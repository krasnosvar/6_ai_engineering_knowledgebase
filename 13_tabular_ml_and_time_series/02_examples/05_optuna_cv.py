"""Учебный поиск глубины дерева на CV, без обращения к test."""
from __future__ import annotations

import optuna
from sklearn.datasets import make_regression
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.model_selection import cross_val_score


def main() -> None:
    x, y = make_regression(
        n_samples=240, n_features=8, noise=20, random_state=23
    )

    def objective(trial: optuna.Trial) -> float:
        depth = trial.suggest_int("max_depth", 2, 12)
        model = ExtraTreesRegressor(
            n_estimators=40, max_depth=depth, min_samples_leaf=2,
            n_jobs=2, random_state=23,
        )
        scores = cross_val_score(
            model, x, y, cv=3, scoring="neg_mean_absolute_error"
        )
        # scikit-learn отдаёт минус MAE, чтобы больший балл был лучше.
        # Мы минимизируем ошибку в исходных единицах, поэтому меняем знак.
        return -float(scores.mean())

    study = optuna.create_study(
        direction="minimize", sampler=optuna.samplers.TPESampler(seed=23)
    )
    study.optimize(objective, n_trials=12)
    print("CV MAE:", round(study.best_value, 2))
    print("best params:", study.best_params)
    assert 2 <= study.best_params["max_depth"] <= 12
    print("PASS: выбранный параметр находится в заданном диапазоне")


if __name__ == "__main__":
    main()
