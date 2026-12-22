"""Проверим ручной расчёт из урока 20 перед обучением сети."""
import torch

# Вход 2, правильный ответ 10. Менять будем только три параметра.
# requires_grad просит PyTorch запомнить, как они повлияли на ошибку.
w = torch.tensor(3., requires_grad=True)
b = torch.tensor(1., requires_grad=True)
v = torch.tensor(2., requires_grad=True)

# Прямой проход. ReLU заменяет отрицательный результат нулём.
hidden = torch.relu(w * 2 + b)  # Сейчас 3 * 2 + 1 = 7.
prediction = v * hidden        # 2 * 7 = 14.
loss = (prediction - 10)**2    # Промах на 4 даёт квадрат ошибки 16.
print("Скрытый выход, прогноз, потеря", hidden.item(), prediction.item(),
      loss.item())

# Обратный проход идёт от потери к параметрам. Числа пока не меняются.
loss.backward()
# У прогноза производная потери равна 8. К v сигнал идёт через 7,
# к b через 2, а к w ещё и через вход 2. Результаты хранятся в .grad.
grad = [float(p.grad) for p in (w, b, v)]
print("Производные по w, b, v", grad)
# Ручная проверка пригодится и при изменении входных весов.
slope = 2 * (prediction.item() - 10)
through_relu = slope * v.item() if hidden.item() > 0 else 0
assert grad == [2 * through_relu, through_relu, slope * hidden.item()]
