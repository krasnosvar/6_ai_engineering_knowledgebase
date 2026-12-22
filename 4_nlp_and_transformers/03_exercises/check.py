"""Проверка задания. Без флага проверяет task.py, с --answers - эталон."""
import argparse
import importlib.util
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('--answers', action='store_true')
options = parser.parse_args()

folder = Path(__file__).resolve().parent
if options.answers:
    source = folder.parent / '04_exercises_answers/solution.py'
else:
    source = folder / 'task.py'

# Загружаем выбранный файл как модуль m, чтобы вызывать его функции.
spec = importlib.util.spec_from_file_location('student', source)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def expect_value_error(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError('Expected ValueError')


# 1. Большие числа: exp(1000) переполнит float без вычитания максимума.
a = m.softmax([1000., 1000.])
assert abs(a[0] - .5) < 1e-12 and abs(a[1] - .5) < 1e-12
b = m.softmax([-1000., 0., 1000.])
assert abs(sum(b) - 1) < 1e-12 and b[-1] > .999

# 2. True - позиция может смотреть на столбец (себя и прошлое).
assert m.causal_allowed(3) == [
    [True, False, False],
    [True, True, False],
    [True, True, True],
]

expect_value_error(lambda: m.softmax([]))
expect_value_error(lambda: m.softmax([float('inf')]))
expect_value_error(lambda: m.softmax([float('-inf')]))
expect_value_error(lambda: m.softmax([float('nan')]))
expect_value_error(lambda: m.causal_allowed(0))
expect_value_error(lambda: m.causal_allowed(True))  # bool - не число позиций
expect_value_error(lambda: m.causal_allowed(1.5))

# 3. Веса attention с причинной маской: буфер из урока 02.
w = m.causal_attention_weights([[1., 99.], [0., 0.]])
assert w[0] == [1.0, 0.0]  # будущее 99 не видно первой позиции
assert abs(w[1][0] - 0.5) < 1e-12 and abs(w[1][1] - 0.5) < 1e-12
for bad_scores in ([], [[1., 2.]], [[1., float('nan')], [0., 0.]]):
    expect_value_error(lambda s=bad_scores: m.causal_attention_weights(s))

mode = 'answers' if options.answers else 'student'
print('PASS:', source.parent.parent.name, mode)
