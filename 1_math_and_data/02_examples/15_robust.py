"""Как оценить прогноз, если две заявки угадали, а третью нет?"""
import numpy as np

# Прогноз минус фактическое время, в минутах.
errors = np.array([0., 0., 9.])
absolute = abs(errors)
mae = absolute.mean()       # (0 + 0 + 9) / 3
mse = (errors**2).mean()    # (0 + 0 + 81) / 3, уже в минутах в квадрате
rmse = np.sqrt(mse)         # Корень возвращает минуты.
print("MAE и RMSE, мин", mae, rmse)

# До порога 2 потеря Хьюбера растёт квадратично, затем линейно.
# np.where выбирает формулу отдельно для каждой заявки.
small = absolute**2 / 2
large = 2 * (absolute - 1)
penalties = np.where(absolute <= 2, small, large)
print("Потери Хьюбера по заявкам", penalties, "средняя", penalties.mean())
