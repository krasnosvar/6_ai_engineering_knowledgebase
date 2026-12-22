"""Как поймать ошибку в производной до долгого обучения модели?"""
import numpy as np
import torch


def loss(params):
    """Квадрат ошибки для входа 2 и цели 10 из урока 20."""
    w, b, v = params
    hidden = max(0, 2*w + b)
    return (v * hidden - 10)**2


# Сравниваем три расчёта в одной точке. Всегда соблюдаем порядок w, b, v.
p = np.array([3., 1., 2.])
# 1. Вручную. Скрытый выход 7, прогноз 14. Наклон потери по прогнозу
# равен 2 * (14 - 10) = 8. К каждому весу ведёт свой путь.
manual = np.array([8*2*2, 8*2, 8*7])

# 2. Как в уроке 07, меняем один параметр, остальные оставляем на месте.
eps = 1e-5
numeric = []
for index in range(3):
    shift = np.zeros(3)
    shift[index] = eps  # Для веса w сдвиг равен [0.00001, 0, 0].
    slope = (loss(p + shift) - loss(p - shift)) / (2 * eps)
    numeric.append(slope)

# 3. Повторяем расчёт средствами PyTorch, чтобы он записал все операции.
params = torch.tensor(p, requires_grad=True)
w, b, v = params
prediction = v * torch.relu(2*w + b)
(prediction - 10).square().backward()

# Смотрим на самую большую ошибку среди трёх координат.
for method, grad in [("Численно", numeric), ("PyTorch", params.grad.numpy())]:
    error = np.max(np.abs(manual - grad))
    print(method, "градиент", grad, "расхождение", error)
    assert error < 1e-6

# Контроль смысла. Если знак верный, маленький шаг должен снизить потерю.
after = loss(p - .001*manual)
print("До и после", loss(p), after)
assert after < loss(p)
