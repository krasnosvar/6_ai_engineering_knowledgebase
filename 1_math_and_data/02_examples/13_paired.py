"""Достаточно ли 25 дополнительных верных ответов для смены модели?"""
import numpy as np

rng = np.random.default_rng(3)
# В обоих опытах чистый выигрыш 25. Во втором сломалось 150 старых ответов.
for wins, losses in [(25, 0), (175, 150)]:
    # Каждая ячейка относится к одному вопросу. Ноль означает, что обе
    # версии ответили одинаково хорошо или одинаково плохо.
    differences = np.zeros(1000)
    differences[:wins] = 1  # B исправила ошибку A.
    if losses:  # -0 равно 0, срез [-0:] перезаписал бы весь массив.
        differences[-losses:] = -1  # B испортила правильный ответ A.

    # Повторяем оценку на новых наборах из тех же вопросов. С возвращением
    # означает, что вопрос может попасть в набор дважды или не попасть вовсе.
    samples = []
    for _ in range(1000):
        sample = rng.choice(differences, size=1000, replace=True)
        samples.append(sample.mean())
    # Отбрасываем по 2.5% с каждого края распределения средних.
    interval = np.quantile(samples, [.025, .975])
    print("Исправлено", wins, "испорчено", losses)
    print("Прирост и интервал в процентных пунктах",
          100 * differences.mean(), 100 * interval)
    assert np.isclose(differences.mean(), (wins - losses) / 1000)
