"""Сравнение трёх CPU-бустингов и локальное SHAP объяснение."""
from __future__ import annotations

import numpy as np
import shap
from catboost import CatBoostRegressor
from lightgbm import LGBMRegressor
from sklearn.datasets import make_regression
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from xgboost import XGBRegressor


def main() -> None:
    x, y = make_regression(
        n_samples=500, n_features=8, noise=15, random_state=13
    )
    train_x, test_x, train_y, test_y = train_test_split(
        x, y, test_size=.25, random_state=13
    )
    models = {
        "mean baseline": DummyRegressor(strategy="mean"),
        "linear": LinearRegression(),
        "decision tree": DecisionTreeRegressor(
            max_depth=4, random_state=13
        ),
        "CatBoost": CatBoostRegressor(
            allow_writing_files=False,
            iterations=100, depth=5, verbose=False, thread_count=2,
            random_seed=13,
        ),
        "XGBoost": XGBRegressor(
            n_estimators=100, max_depth=4, n_jobs=2,
            random_state=13, verbosity=0,
        ),
        "LightGBM": LGBMRegressor(
            n_estimators=100, max_depth=4, n_jobs=2,
            random_state=13, verbosity=-1,
        ),
    }
    for name, model in models.items():
        model.fit(train_x, train_y)
        pred = model.predict(test_x)
        print(f"{name} MAE={mean_absolute_error(test_y, pred):.2f}")
    explainer = shap.TreeExplainer(models["CatBoost"])
    values = explainer(test_x[:20])
    assert values.values.shape == (20, 8)
    # Восстановим один прогноз. Проверка размера сама по себе не
    # показывает, объясняют ли восемь чисел решение этой модели.
    base = values.base_values[0]
    contributions = values.values[0]
    prediction = models["CatBoost"].predict(test_x[:1])[0]
    print("База", base, "вклады", contributions, "прогноз", prediction)
    assert np.isclose(base + contributions.sum(), prediction)
    print("PASS: SHAP values shape", values.values.shape)


if __name__ == "__main__":
    main()
