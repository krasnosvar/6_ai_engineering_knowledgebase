def one_step(model, optimizer, x, y):
    """Выполнить один шаг обучения (train, zero_grad, loss, backward, step).

    Вернуть значение cross entropy как обычное число float.
    """
    raise NotImplementedError("TODO: один шаг обучения классификатора")


def masked_mean(hidden, mask):
    """Вернуть среднее векторов (B, T, D) по оси T только там, где mask == 1.

    Если в строке маски нет ни одной единицы - поднять ValueError.
    """
    raise NotImplementedError("TODO: среднее по реальным позициям без padding")
