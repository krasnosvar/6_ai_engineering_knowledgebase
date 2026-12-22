"""Сколько заявок нужно, чтобы оценить среднее время ожидания?"""
import numpy as np

rng = np.random.default_rng(9)
probability = .2  # Доля заявок, которым приходится ждать.
minutes = 10      # Остальные обслуживаются сразу.
# Для задержки в 0 или 10 минут стандартное отклонение равно 4 минутам.
spread = minutes * np.sqrt(probability * (1 - probability))

for n in (100, 400):
    # Сравниваем 5000 воображаемых смен одинакового размера n.
    # Каждое число в delayed говорит, сколько заявок ждали в одной смене.
    delayed = rng.binomial(n, probability, 5000)
    # Если ждали 18 из 100, за смену набралось 180 минут ожидания.
    # Делим на все заявки, включая обслуженные сразу. Получаем 1.8 минуты.
    means = delayed * minutes / n
    expected_spread = spread / np.sqrt(n)
    print("Заявок за смену", n, "среднее ожидание, мин", means.mean())
    print("Разброс средних, мин", means.std(), "прогноз", expected_spread)
    assert abs(means.std() - expected_spread) < .03
