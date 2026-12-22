"""Проверка упражнения. Без флага проверяет task.py, с --answers - эталон."""
import argparse
import importlib.util
from pathlib import Path
import numpy as np

parser = argparse.ArgumentParser()
parser.add_argument('--answers', action='store_true')
options = parser.parse_args()

folder = Path(__file__).resolve().parent
if options.answers:
    source = folder.parent / '04_exercises_answers/solution.py'
else:
    source = folder / 'task.py'

# Загружаем файл с решением как модуль m, чтобы вызывать его функции:
# m.cosine(...)
spec = importlib.util.spec_from_file_location('student', source)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def expect_value_error(fn):
    """Вызывает fn() и требует, чтобы она бросила ValueError."""
    try:
        fn()
    except ValueError:
        return  # ожидаемая ошибка - проверка пройдена
    raise AssertionError('Expected ValueError')


# 1. Косинусное сходство (урок 05): перпендикулярные дают 0, обратные - -1.
assert abs(m.cosine([1, 0], [0, 1])) < 1e-12
assert abs(m.cosine([1, 0], [-2, 0]) + 1) < 1e-12
for args in [([], []), ([0, 0], [1, 2]), ([1], [1, 2])]:
    expect_value_error(lambda args=args: m.cosine(*args))

# 2. Градиент MSE (урок 07) для w=0, b=0 и в точке минимума (там он нулевой).
assert m.mse_gradient(0, 0, [1, 2], [3, 5]) == (-13., -8.)
assert m.mse_gradient(2, 1, [1, 2], [3, 5]) == (0., 0.)
expect_value_error(lambda: m.mse_gradient(0, 0, [1], []))
expect_value_error(lambda: m.mse_gradient(0, 0, [], []))

# 3. Стандартизация по столбцам только по train (уроки 11 и 13).
tr_out, te_out = m.standardize_columns([[1., 10.], [2., 20.], [3., 30.]],
                                       [[100., 20.]])
assert np.allclose(tr_out.mean(axis=0), [0., 0.])
assert np.allclose(tr_out.std(axis=0), [1., 1.])
assert tr_out.shape == (3, 2) and te_out.shape == (1, 2)
assert abs(te_out[0, 1]) < 1e-12 and te_out[0, 0] > 100
for bad_tr, bad_te in [
    ([[1.], [float("nan")]], [[2.]]),
    ([[1.], [2.]], [[float("inf")]]),
    ([], [[1.]]),
    ([1., 2.], [3.]),
    ([[1., 2.]], [[1.]]),
    ([[5., 1.], [5., 2.]], [[5., 3.]]),  # первый столбец константный: std = 0
]:
    expect_value_error(lambda a=bad_tr, b=bad_te: m.standardize_columns(a, b))

# 4. Softmax с температурой: числа из таблицы урока 16.
for t, expected in [(0.5, [0.867, 0.117, 0.016]),
                    (1, [0.665, 0.245, 0.090]),
                    (2, [0.506, 0.307, 0.186])]:
    probs = m.softmax_with_temperature([2, 1, 0], t)
    assert [round(p, 3) for p in probs] == expected, (t, probs)
    assert abs(sum(probs) - 1) < 1e-12

# Сдвиг всех logits на 1000 и малая температура не должны переполнять float.
shifted = m.softmax_with_temperature([1000, 999, 998], 1)
assert [round(p, 3) for p in shifted] == [0.665, 0.245, 0.090]
assert m.softmax_with_temperature([1e308, 0.0], 0.1) == [1.0, 0.0]
assert m.softmax_with_temperature([5], 0.1) == [1.0]
for args in [([], 1), ([1, 2], 0), ([1, 2], -1)]:
    expect_value_error(lambda args=args: m.softmax_with_temperature(*args))

# 5. Perplexity: пример урока 16 и уверенная модель (все p = 1).
assert abs(m.perplexity([0.5, 0.25, 0.8]) - 10 ** (1 / 3)) < 1e-9
assert m.perplexity([1, 1, 1]) == 1.0
assert abs(m.perplexity([0.25, 0.25]) - 4) < 1e-9
for probs in [[], [0.5, 0], [1.2], [-0.1]]:
    expect_value_error(lambda probs=probs: m.perplexity(probs))



expect_value_error(lambda: m.distances([[1]], [[1]]))
expect_value_error(lambda: m.distances(1, 1))
assert np.allclose(m.distances([3, 0], [0, 4]), [7, 5])
expect_value_error(lambda: m.distances([], []))
expect_value_error(lambda: m.distances([1], [1, 2]))

assert np.allclose(m.unit_vector([-3, 4]), [-0.6, 0.8])
expect_value_error(lambda: m.unit_vector([0]))

assert np.allclose(m.project([3, 1], [2, 2]), [2, 2])
expect_value_error(lambda: m.project([3], [0]))

assert m.rank([[1, 100], [2, 200]]) == 1
assert m.rank([[1, 100], [2, 201]]) == 2

assert np.allclose(m.compress([[4, 0], [0, 1]], 1), [[4, 0], [0, 0]])
expect_value_error(lambda: m.compress([[1]], 2))

assert np.allclose(m.centered([[1, 4], [3, 2]], [[7, 8]]), [[5, 5]])

assert [m.relu_grad(x) for x in [-1, 0, 2]] == [0, 0, 1]

assert tuple(m.two_layer(2, 10, 3, 1, 2)) == (32, 16, 56)
assert tuple(m.two_layer(-1, 2, 3, 1, 2)) == (0, 0, 0)

assert m.step(4, .75) == -2
expect_value_error(lambda: m.step(1, 0))

assert np.isclose(m.slope(lambda x: x*x, -3, .1), -6)
expect_value_error(lambda: m.slope(abs, 1, 0))

assert m.zero_fail(2, .5) == .25 and m.zero_fail(0, 1) == 1
expect_value_error(lambda: m.zero_fail(1, -1))

assert np.isclose(m.alarm(.1, .9, .1), .5)
expect_value_error(lambda: m.alarm(.1, 0, 0))

assert m.mean_se(4, 100) == .4
expect_value_error(lambda: m.mean_se(4, 0))

assert m.expected([0, 10], [.8, .2]) == 2
expect_value_error(lambda: m.expected([1], [.5]))

assert np.isclose(m.p95([100, 1, 2, 3, 4]), 80.8)
expect_value_error(lambda: m.p95([]))

assert list(m.outliers([100, 1, 2, 3, 4])) == [100]
assert list(m.outliers([2, 2, 2])) == []

assert m.covariance([1, 2, 3], [2, 4, 6]) == 2
expect_value_error(lambda: m.covariance([1], [2]))

assert np.isclose(m.pearson([1, 2], [5, 4]), -1)
expect_value_error(lambda: m.pearson([1, 1], [1, 2]))

assert m.paired_delta([0, 1], [1, 1]) == .5
expect_value_error(lambda: m.paired_delta([0], []))

assert m.resample([0, 1, 1], [1, 0, 1], [1, 1, 2]) == -2/3

assert m.group_size(.5, .05) == 1568
expect_value_error(lambda: m.group_size(.5, 0))

assert np.isclose(m.relative(.2, .15), -.25)
expect_value_error(lambda: m.relative(0, 1))

assert np.isclose(m.rmse([-3, 4]), np.sqrt(12.5))
expect_value_error(lambda: m.rmse([]))

assert m.huber(-9, 2) == 16 and m.huber(1, 2) == .5
expect_value_error(lambda: m.huber(0, 0))

assert m.cross_entropy([0, 1], [0, 1]) == 0
assert np.isinf(m.cross_entropy([1, 0], [0, 1]))
assert np.isclose(m.cross_entropy([.5, .5], [.8, .2]), .91629073)

assert np.isclose(m.kl([.5, .5], [.8, .2]), .22314355)
assert m.kl([.2, .8], [.2, .8]) == 0

assert np.isclose(m.logsumexp([1000, 999]), 1000.31326169)
expect_value_error(lambda: m.logsumexp([np.nan]))

assert m.finite([0, -2]) and not m.finite([np.inf, 0])
assert not m.finite([np.nan])

assert m.packed(3, 4) == 2 and m.packed(4, 16) == 8
expect_value_error(lambda: m.packed(-1, 4))

assert m.adam_bytes(100, 10) == 520
assert m.adam_bytes(100, 100) == 1600
expect_value_error(lambda: m.adam_bytes(1, 2))

mode = 'answers' if options.answers else 'student'
print('PASS:', source.parent.parent.name, mode)
