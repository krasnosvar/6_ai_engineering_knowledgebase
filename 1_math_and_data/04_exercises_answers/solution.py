import math
import numpy as np


def cosine(a, b):
    """Косинус угла: скалярное произведение / произведение длин."""
    if not a or len(a) != len(b):
        raise ValueError("Нужны непустые векторы одинаковой длины")
    length_a = math.sqrt(sum(v * v for v in a))
    length_b = math.sqrt(sum(v * v for v in b))
    if length_a == 0 or length_b == 0:
        raise ValueError("У нулевого вектора нет направления")
    dot = sum(p * q for p, q in zip(a, b))
    return dot / (length_a * length_b)


def mse_gradient(w, b, x, y):
    """Производные MSE по w и b для модели y_hat = w*x + b."""
    if not x or len(x) != len(y):
        raise ValueError("Нужны непустые списки одинаковой длины")
    errors = [w * a + b - t for a, t in zip(x, y)]
    dw = 2 * sum(e * a for e, a in zip(errors, x)) / len(x)
    db = 2 * sum(errors) / len(x)
    return dw, db


def standardize_columns(train, test):
    """Стандартизует столбцы обеих таблиц по среднему и std только train."""
    tr = np.asarray(train, dtype=float)
    te = np.asarray(test, dtype=float)
    if tr.ndim != 2 or te.ndim != 2 or tr.size == 0 or te.size == 0:
        raise ValueError("Нужны непустые двумерные таблицы")
    if tr.shape[1] != te.shape[1]:
        raise ValueError("Число признаков в train и test должно совпадать")
    if not (np.isfinite(tr).all() and np.isfinite(te).all()):
        raise ValueError("В таблицах есть NaN или бесконечность")
    mean = tr.mean(axis=0)
    std = tr.std(axis=0)
    if np.any(std == 0):
        raise ValueError("Нулевое отклонение в train")
    return (tr - mean) / std, (te - mean) / std


def softmax_with_temperature(logits, t):
    """Вероятности токенов: устойчивый softmax от (logits - max) / t."""
    if not logits:
        raise ValueError("Нужен непустой список logits")
    if t <= 0:
        raise ValueError("Температура должна быть больше 0")
    # Вычитаем максимум ДО деления на t: тогда наибольший аргумент экспоненты
    # равен 0.0 и не переполняется ни при больших logits, ни при малом t > 0.
    top = max(logits)
    exps = [math.exp((z - top) / t) for z in logits]
    total = sum(exps)
    return [e / total for e in exps]


def perplexity(token_probs):
    """Экспонента средней потери -ln(p) по токенам фразы."""
    if not token_probs:
        raise ValueError("Нужен непустой список вероятностей")
    for p in token_probs:
        # ln(0) не существует, а вероятность больше 1 - ошибка входа.
        if not 0 < p <= 1:
            raise ValueError("Вероятность должна быть в (0, 1]")
    mean_loss = sum(-math.log(p) for p in token_probs) / len(token_probs)
    return math.exp(mean_loss)




def distances(a, b):
    """Верните пару расстояний L1 и L2. Разные формы или пустой вектор
    запрещены."""
    if np.ndim(a) != 1 or not len(a) or np.shape(a) != np.shape(b):
        raise ValueError
    diff = np.subtract(a, b, dtype=float)
    return abs(diff).sum(), np.linalg.norm(diff)


def unit_vector(x):
    """Нормируйте вектор по L2. Для нулевой длины вызовите ValueError."""
    length = np.linalg.norm(x)
    if not length:
        raise ValueError
    return np.asarray(x) / length


def project(x, v):
    """Верните проекцию на направление v. Нулевое направление запрещено."""
    v = np.asarray(v, dtype=float)
    if not v @ v:
        raise ValueError
    return v * (x @ v) / (v @ v)


def rank(x):
    """Найдите ранг двумерной матрицы с помощью NumPy."""
    return np.linalg.matrix_rank(x)


def compress(x, k):
    """Восстановите матрицу через k компонент SVD без центрирования.
    Требуется 1 <= k <= min(shape)."""
    if not 1 <= k <= min(np.shape(x)):
        raise ValueError
    u, s, vt = np.linalg.svd(x, full_matrices=False)
    return (u[:, :k] * s[:k]) @ vt[:k]


def centered(train, test):
    """Вычтите средние столбцов train из test."""
    return np.asarray(test) - np.mean(train, axis=0)


def relu_grad(z):
    """Верните выбранную производную ReLU для одного числа z."""
    return float(z > 0)


def two_layer(x, y, w, b, v):
    """Верните производные квадрата ошибки по w, b и v для сети урока."""
    z = w * x + b
    h = max(z, 0)
    dp = 2 * (v * h - y)
    dz = dp * v * relu_grad(z)
    return dz * x, dz, dp * h


def step(w, rate):
    """Один шаг спуска для квадрата w. Неположительный шаг запрещён."""
    if rate <= 0:
        raise ValueError
    return w - 2 * rate * w


def slope(f, x, h):
    """Оцените производную центральной разностью с положительным h."""
    if h <= 0:
        raise ValueError
    return (f(x + h) - f(x - h)) / (2 * h)


def zero_fail(n, p):
    """Вероятность нуля ошибок за n независимых запросов. Проверьте n >=
    0 и p от 0 до 1."""
    if n < 0 or not 0 <= p <= 1:
        raise ValueError
    return (1 - p)**n


def alarm(prior, recall, false_rate):
    """Вероятность сбоя при тревоге. Даны доля сбоев, шанс тревоги при
    сбое и без него. Исключите невозможное условие."""
    if not all(0 <= p <= 1 for p in (prior, recall, false_rate)):
        raise ValueError
    hit = prior * recall
    total = hit + (1 - prior) * false_rate
    if not total:
        raise ValueError
    return hit / total


def mean_se(std, n):
    """Верните стандартную ошибку среднего для независимых наблюдений.
    Нужны n > 0 и std >= 0."""
    if std < 0 or n <= 0:
        raise ValueError
    return std / math.sqrt(n)


def expected(values, probs):
    """Ожидание дискретной величины. Вероятности неотрицательны и дают
    единицу. Длины равны."""
    if min(probs) < 0 or not math.isclose(sum(probs), 1):
        raise ValueError
    return sum(v*p for v, p in zip(values, probs, strict=True))


def p95(x):
    """Верните p95 с линейной интерполяцией, исключите пустую выборку."""
    if not len(x):
        raise ValueError
    return np.quantile(x, .95)


def outliers(x):
    """Верните значения за границами правила Тьюки в исходном порядке."""
    lo, hi = np.quantile(x, [.25, .75])
    pad = 1.5 * (hi - lo)
    return [v for v in x if v < lo - pad or v > hi + pad]


def covariance(x, y):
    """Выборочная ковариация двух равных по длине рядов, минимум две
    пары."""
    if len(x) != len(y) or len(x) < 2:
        raise ValueError
    return np.cov(x, y, ddof=1)[0, 1]


def pearson(x, y):
    """Верните коэффициент Пирсона. Отклоните постоянные признаки."""
    if np.std(x) == 0 or np.std(y) == 0:
        raise ValueError
    return np.corrcoef(x, y)[0, 1]


def paired_delta(a, b):
    """Среднее B минус A на парных ответах. Нужны равные ненулевые длины."""
    if not len(a) or len(a) != len(b):
        raise ValueError
    return np.mean(np.subtract(b, a, dtype=float))


def resample(a, b, indices):
    """Один шаг парного bootstrap по заданным индексам с повторами."""
    return paired_delta(np.asarray(a)[indices], np.asarray(b)[indices])


def group_size(p, delta):
    """Оцените число наблюдений на одну группу по формуле урока.
    Требуется 0 < p < 1 и 0 < delta < 1."""
    if not 0 < p < 1 or not 0 < delta < 1:
        raise ValueError
    return math.ceil(2*p*(1-p)*(1.96 + .84)**2 / delta**2)


def relative(a, b):
    """Верните относительное изменение от a к b. Нулевая база запрещена."""
    if a == 0:
        raise ValueError
    return (b - a) / a


def rmse(errors):
    """Из непустого ряда ошибок верните корень среднего квадрата."""
    if not len(errors):
        raise ValueError
    return np.sqrt(np.mean(np.asarray(errors, float)**2))


def huber(error, delta):
    """Потеря Хьюбера на одном наблюдении при положительном пороге."""
    if delta <= 0:
        raise ValueError
    a = abs(error)
    return a*a/2 if a <= delta else delta*(a - delta/2)


def cross_entropy(p, q):
    """Для двух нормированных распределений верните среднюю CE. Учтите
    нулевые компоненты."""
    total = 0.
    for a, b in zip(p, q, strict=True):
        if a:
            if not b:
                return math.inf
            total -= a * math.log(b)
    return total


def kl(p, q):
    """Вычислите KL(p||q) для нормированных распределений."""
    return cross_entropy(p, q) - cross_entropy(p, p)


def logsumexp(x):
    """Устойчивый логарифм суммы экспонент. Нужен непустой ряд конечных
    значений."""
    if not len(x) or not np.isfinite(x).all():
        raise ValueError
    a = np.asarray(x, float)
    return a.max() + np.log(np.exp(a - a.max()).sum())


def finite(x):
    """Верните True, если все элементы конечны."""
    return bool(np.isfinite(x).all())


def packed(n, bits):
    """Байты для n неотрицательного числа параметров с упаковкой по 4, 8,
    16, 32 или 64 бита. Округлите вверх."""
    if n < 0 or bits not in (4, 8, 16, 32, 64):
        raise ValueError
    return (n * bits + 7) // 8


def adam_bytes(total, trainable):
    """Все веса FP32 плюс градиенты и два состояния для обучаемой части.
    Проверьте 0 <= trainable <= total."""
    if not 0 <= trainable <= total:
        raise ValueError
    return 4 * total + 12 * trainable
