"""Как программа находит правило по готовым ответам?

Мы знаем секретное правило y = 2x + 1 и по нему создаём пять пар чисел.
Обучение получает только пары. Если из нулей оно придёт к весу 2 и
добавке 1, значит, наш способ исправлять ошибку сработал на этих данных.

Формулы - из урока 1_math_and_data/01_theory/07_gradients.md.
"""
import math


def loss(w, b, x, y):
    """MSE: средний квадрат ошибки по всем примерам."""
    squared_errors = []
    # zip берёт вход и правильный ответ из одной и той же строки.
    for value, target in zip(x, y):
        prediction = w * value + b
        error = prediction - target
        # Без квадрата ошибки +3 и -3 взаимно уничтожились бы.
        squared_errors.append(error ** 2)
    return sum(squared_errors) / len(x)


def gradient(w, b, x, y):
    """Пара производных MSE: (dL/dw, dL/db)."""
    dw = db = 0.0
    for value, target in zip(x, y):
        error = w * value + b - target
        # Производная квадрата ошибки даёт 2 * error.
        # Вес влияет на прогноз через вход, добавка b действует напрямую.
        dw += 2 * error * value
        db += 2 * error
    # В loss усредняли квадраты. Здесь усредняем их производные.
    return dw / len(x), db / len(x)


def main():
    # Пять точек, лежащих точно на прямой y = 2x + 1.
    x = [-2.0, -1.0, 0.0, 1.0, 2.0]
    y = [2 * a + 1 for a in x]

    w = 0.0
    b = 0.0

    # Сдвинем только w на крошечную величину вправо и влево.
    # Разность ошибок делим на расстояние 2 * eps между точками.
    # Так можно проверить знак и величину dw независимо от формулы.
    eps = 1e-5
    analytic = gradient(w, b, x, y)[0]
    numeric = (loss(w + eps, b, x, y) - loss(w - eps, b, x, y)) / (2 * eps)
    assert math.isclose(analytic, numeric, abs_tol=1e-7)

    # Градиентный спуск: 100 шагов против градиента со скоростью 0.1.
    learning_rate = 0.1
    before = loss(w, b, x, y)
    for _ in range(100):
        dw, db = gradient(w, b, x, y)
        # Первый раз dw = -8, db = -2. Вычитаем отрицательные числа,
        # поэтому получаем w = 0.8 и b = 0.2. Затем считаем заново.
        w -= learning_rate * dw
        b -= learning_rate * db

    print(f"градиент по w: формула={analytic:.5f}, численно={numeric:.5f}")
    after = loss(w, b, x, y)
    print(f"ошибка {before:.6f} -> {after:.9f}; w={w:.5f}, b={b:.5f}")
    assert abs(w - 2) < 1e-5 and abs(b - 1) < 1e-5


if __name__ == "__main__":
    main()
