def reserve(balance, step, count):
    """Все значения в целых микроцентах, кроме числа шагов count. Верни
    остаток после резерва. Запрети отрицательный баланс,
    неположительные шаг и число шагов, дроби, bool и перерасход."""
    if any(type(x) is not int for x in (balance, step, count)):
        raise ValueError
    if min(step, count) <= 0 or step * count > balance:
        raise ValueError
    return balance - step * count
