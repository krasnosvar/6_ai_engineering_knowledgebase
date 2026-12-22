"""Последовательный backtest синтетического дневного спроса."""
from __future__ import annotations

import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import TimeSeriesSplit


def main() -> None:
    rng = np.random.default_rng(21)
    t = np.arange(240)
    y = 30 + .04 * t + 8 * np.sin(2 * np.pi * t / 7) + rng.normal(0, 2, len(t))
    # Прогноз выдаём сразу на две недели. В последний день окна
    # доступны продажи ровно 14 дней назад, но ещё не 7 дней назад.
    horizon = 14
    x = np.column_stack([
        t,
        np.sin(2 * np.pi * t / 7),
        np.cos(2 * np.pi * t / 7),
        np.r_[np.repeat(np.nan, horizon), y[:-horizon]],
    ])
    splitter = TimeSeriesSplit(n_splits=4, test_size=horizon, gap=0)
    model_errors, baseline_errors = [], []
    for train, valid in splitter.split(x):
        # Для каждой даты проверим, откуда пришло наблюдение в последнем
        # столбце. Даже самый поздний источник должен быть в обучении.
        source_days = valid - horizon
        assert np.isin(source_days, train).all()
        assert np.array_equal(x[valid, -1], y[source_days])
        model = HistGradientBoostingRegressor(
            max_iter=100, max_leaf_nodes=7, random_state=21
        )
        model.fit(x[train], y[train])
        prediction = model.predict(x[valid])
        model_errors.append(mean_absolute_error(y[valid], prediction))
        # Для всего горизонта повторяем последнюю известную неделю.
        seasonal = np.resize(y[train[-7:]], len(valid))
        baseline_errors.append(mean_absolute_error(y[valid], seasonal))
    print("MAE model per window:", np.round(model_errors, 2))
    print("MAE seasonal baseline:", np.round(baseline_errors, 2))
    assert len(model_errors) == len(baseline_errors) == 4


if __name__ == "__main__":
    main()
