import numpy as np  # пригодится в standardize_columns


def cosine(a, b):
    """Вернуть косинусное сходство векторов a и b.

    Пустые входы, разные длины и нулевой вектор - ValueError.
    """
    raise NotImplementedError("TODO: косинусное сходство и проверки входа")


def mse_gradient(w, b, x, y):
    """Вернуть пару (dL/dw, dL/db) для MSE модели y_hat = w*x + b.

    Пустые списки или списки разной длины - ValueError.
    """
    raise NotImplementedError("TODO: производные средней квадратичной ошибки")


def standardize_columns(train, test):
    """Стандартизовать столбцы train и test по среднему и std ТОЛЬКО от train.

    Ожидаем две непустые двумерные таблицы с одинаковым числом столбцов.
    Нарушение формы, NaN, бесконечность или нулевое std в train - ValueError.
    """
    raise NotImplementedError("TODO: стандартизация по train без утечки")


def softmax_with_temperature(logits, t):
    """Вернуть список вероятностей softmax((logits - max) / t).

    Пустые logits или t <= 0 - ValueError. Огромные logits вроде
    [1000, 999] не должны вызывать переполнение.
    """
    raise NotImplementedError("TODO: устойчивый softmax с температурой")


def perplexity(token_probs):
    """Вернуть exp(средняя потеря -ln p) по вероятностям правильных токенов.

    Пустой список или вероятность вне (0, 1] - ValueError.
    """
    raise NotImplementedError("TODO: perplexity по вероятностям токенов")


def distances(a, b):
    """Верните пару расстояний L1 и L2. Разные формы или пустой вектор
    запрещены."""
    raise NotImplementedError("Реализуйте distances")


def unit_vector(x):
    """Нормируйте вектор по L2. Для нулевой длины вызовите ValueError."""
    raise NotImplementedError("Реализуйте unit_vector")


def project(x, v):
    """Верните проекцию на направление v. Нулевое направление запрещено."""
    raise NotImplementedError("Реализуйте project")


def rank(x):
    """Найдите ранг двумерной матрицы с помощью NumPy."""
    raise NotImplementedError("Реализуйте rank")


def compress(x, k):
    """Восстановите матрицу через k компонент SVD без центрирования.
    Требуется 1 <= k <= min(shape)."""
    raise NotImplementedError("Реализуйте compress")


def centered(train, test):
    """Вычтите средние столбцов train из test."""
    raise NotImplementedError("Реализуйте centered")


def relu_grad(z):
    """Верните выбранную производную ReLU для одного числа z."""
    raise NotImplementedError("Реализуйте relu_grad")


def two_layer(x, y, w, b, v):
    """Верните производные квадрата ошибки по w, b и v для сети урока."""
    raise NotImplementedError("Реализуйте two_layer")


def step(w, rate):
    """Один шаг спуска для квадрата w. Неположительный шаг запрещён."""
    raise NotImplementedError("Реализуйте step")


def slope(f, x, h):
    """Оцените производную центральной разностью с положительным h."""
    raise NotImplementedError("Реализуйте slope")


def zero_fail(n, p):
    """Вероятность нуля ошибок за n независимых запросов. Проверьте n >=
    0 и p от 0 до 1."""
    raise NotImplementedError("Реализуйте zero_fail")


def alarm(prior, recall, false_rate):
    """Вероятность сбоя при тревоге. Даны доля сбоев, шанс тревоги при
    сбое и без него. Исключите невозможное условие."""
    raise NotImplementedError("Реализуйте alarm")


def mean_se(std, n):
    """Верните стандартную ошибку среднего для независимых наблюдений.
    Нужны n > 0 и std >= 0."""
    raise NotImplementedError("Реализуйте mean_se")


def expected(values, probs):
    """Ожидание дискретной величины. Вероятности неотрицательны и дают
    единицу. Длины равны."""
    raise NotImplementedError("Реализуйте expected")


def p95(x):
    """Верните p95 с линейной интерполяцией, исключите пустую выборку."""
    raise NotImplementedError("Реализуйте p95")


def outliers(x):
    """Верните значения за границами правила Тьюки в исходном порядке."""
    raise NotImplementedError("Реализуйте outliers")


def covariance(x, y):
    """Выборочная ковариация двух равных по длине рядов, минимум две
    пары."""
    raise NotImplementedError("Реализуйте covariance")


def pearson(x, y):
    """Верните коэффициент Пирсона. Отклоните постоянные признаки."""
    raise NotImplementedError("Реализуйте pearson")


def paired_delta(a, b):
    """Среднее B минус A на парных ответах. Нужны равные ненулевые длины."""
    raise NotImplementedError("Реализуйте paired_delta")


def resample(a, b, indices):
    """Один шаг парного bootstrap по заданным индексам с повторами."""
    raise NotImplementedError("Реализуйте resample")


def group_size(p, delta):
    """Оцените число наблюдений на одну группу по формуле урока.
    Требуется 0 < p < 1 и 0 < delta < 1."""
    raise NotImplementedError("Реализуйте group_size")


def relative(a, b):
    """Верните относительное изменение от a к b. Нулевая база запрещена."""
    raise NotImplementedError("Реализуйте relative")


def rmse(errors):
    """Из непустого ряда ошибок верните корень среднего квадрата."""
    raise NotImplementedError("Реализуйте rmse")


def huber(error, delta):
    """Потеря Хьюбера на одном наблюдении при положительном пороге."""
    raise NotImplementedError("Реализуйте huber")


def cross_entropy(p, q):
    """Для двух нормированных распределений верните среднюю CE. Учтите
    нулевые компоненты."""
    raise NotImplementedError("Реализуйте cross_entropy")


def kl(p, q):
    """Вычислите KL(p||q) для нормированных распределений."""
    raise NotImplementedError("Реализуйте kl")


def logsumexp(x):
    """Устойчивый логарифм суммы экспонент. Нужен непустой ряд конечных
    значений."""
    raise NotImplementedError("Реализуйте logsumexp")


def finite(x):
    """Верните True, если все элементы конечны."""
    raise NotImplementedError("Реализуйте finite")


def packed(n, bits):
    """Байты для n неотрицательного числа параметров с упаковкой по 4, 8,
    16, 32 или 64 бита. Округлите вверх."""
    raise NotImplementedError("Реализуйте packed")


def adam_bytes(total, trainable):
    """Все веса FP32 плюс градиенты и два состояния для обучаемой части.
    Проверьте 0 <= trainable <= total."""
    raise NotImplementedError("Реализуйте adam_bytes")
