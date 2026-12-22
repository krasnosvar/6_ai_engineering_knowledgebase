def softmax(values):
    """Вернуть список вероятностей устойчивого softmax по конечным числам.

    Пустой список или неконечные значения (inf, -inf, nan) - ValueError.
    """
    raise NotImplementedError("TODO: устойчивый softmax для конечных оценок")


def causal_allowed(length):
    """Вернуть квадратную матрицу bool (j <= i) для положительного int length.

    Нецелое число, bool или length < 1 - ValueError.
    """
    raise NotImplementedError("TODO: матрица разрешений причинной маски")


def causal_attention_weights(scores):
    """Вернуть матрицу весов attention с причинной маской по квадрату scores.

    В строке i softmax считается только по разрешённым столбцам 0..i,
    а будущие столбцы j > i получают вес 0.0.
    """
    raise NotImplementedError("TODO: веса attention с причинной маской")
