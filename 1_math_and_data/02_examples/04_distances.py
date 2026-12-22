"""У кого спросить рекомендацию для первого зрителя?"""
import numpy as np

# Строка = зритель, столбец = фильм. Порядок фильмов у всех один.
users = np.array([[5, 4, 1], [4, 5, 1], [1, 1, 5]], dtype=float)
# users[1:] берёт второго и третьего. Из каждой строки вычитаем первую.
delta = users[1:] - users[0]
print("Разницы по фильмам", delta)

# У второго зрителя разницы [-1, 1, 0]. Если сложить их со знаками,
# получится ноль. Берём модули и складываем внутри каждой строки.
l1 = abs(delta).sum(axis=1)
l2 = np.linalg.norm(delta, axis=1)  # Корень из 1 + 1 + 0 для первой пары.
print("Расстояния до зрителей 2 и 3", "L1", l1, "L2", l2)

# Теперь сравним только направление вкусов. keepdims оставляет длины
# столбцом, чтобы у каждой строки был свой делитель.
lengths = np.linalg.norm(users, axis=1, keepdims=True)
unit = users / lengths
# У векторов длины 1 скалярное произведение равно косинусу.
similarity = unit[1:] @ unit[0]
print("Косинусы", similarity)
# Позиция 0 в списке кандидатов соответствует зрителю номер 2.
print("Ближе по направлению зритель", 2 + similarity.argmax())
# Независимая сверка по одной строке без операций сразу над таблицей.
for i, row in enumerate(delta):
    assert np.isclose(l2[i], sum(value**2 for value in row)**0.5)
assert np.allclose(np.linalg.norm(unit, axis=1), 1)
assert similarity.argmax() == 0
