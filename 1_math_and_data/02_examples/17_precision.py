"""Почему компьютер может потерять единицу при сложении?"""
import numpy as np

# В обычной арифметике (x + 1) - x всегда равно 1.
# Сохраняем оба слагаемых в одном формате, чтобы сравнить точность.
for dtype in (np.float16, np.float32, np.float64):
    x = dtype(10000)
    increased = x + dtype(1)
    print(dtype, "сохранённая прибавка", increased - x)

# Вторая проблема возникает при подсчёте вероятностей двух классов.
# Нужен логарифм суммы экспонент, но exp(1000) не помещается в float64.
scores = np.array([1000., 999.])
largest = scores.max()
# Выносим exp(1000) за скобки. Внутри останутся exp(0) и exp(-1).
shifted = scores - largest
value = largest + np.log(np.exp(shifted).sum())
print("После сдвига", shifted, "логарифм исходной суммы", value)
assert np.isclose(value, 1000.31326169)
