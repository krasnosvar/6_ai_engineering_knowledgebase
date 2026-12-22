"""Упражнения на лаги и безопасное временное разбиение."""


def make_lags(values, lag):
    """Верни (X, y), где каждая строка X содержит только прошлые значения."""
    raise NotImplementedError("TODO: построить lag-признаки")


def time_split(values, validation_size):
    """Верни последовательные train и validation с validation в конце."""
    raise NotImplementedError("TODO: сделать временное разбиение")
