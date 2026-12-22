"""Эталон: проверка диапазонов и построение только прошлых лагов."""


def make_lags(values, lag):
    if type(lag) is not int or lag < 1 or lag >= len(values):
        raise ValueError("lag должен быть int от 1 до len(values)-1")
    features = [list(values[i - lag:i]) for i in range(lag, len(values))]
    targets = list(values[lag:])
    return features, targets


def time_split(values, validation_size):
    if not values:
        raise ValueError("ряд не должен быть пустым")
    if type(validation_size) is not int:
        raise ValueError("размер validation должен быть целым числом")
    if not 1 <= validation_size < len(values):
        raise ValueError("validation должен быть непустым и меньше ряда")
    split_at = len(values) - validation_size
    return list(values[:split_at]), list(values[split_at:])
