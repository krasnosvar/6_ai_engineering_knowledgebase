"""Проверка задания. Без флага проверяет task.py, с --answers - эталон."""
import argparse
import importlib.util
import math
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


# Размер карты признаков свёртки из урока 01.
assert m.conv_output_size(3, 2) == 2
assert m.conv_output_size(3, 2, padding=0, stride=2) == 1
assert m.conv_output_size(8, 3, padding=1, stride=1) == 8
expect_value_error(lambda: m.conv_output_size(2, 5, padding=0, stride=1))
expect_value_error(lambda: m.conv_output_size(8, 3, padding=-1))
expect_value_error(lambda: m.conv_output_size(True, 1))

assert m.iou((0, 0, 2, 2), (0, 0, 2, 2)) == 1
assert m.iou((0, 0, 1, 1), (2, 2, 3, 3)) == 0
assert abs(m.iou((0, 0, 2, 2), (1, 1, 3, 3)) - 1 / 7) < 1e-12
expect_value_error(lambda: m.iou((0, 0, 0, 1), (0, 0, 1, 1)))

expect_value_error(lambda: m.iou((0, 0, "2", 2), (0, 0, 1, 1)))

t = {'a': {'x': 1}, 'b': {'x': 2}}
assert m.document_accuracy(t, {'a': {'x': 1}}, ['x']) == .5
assert m.document_accuracy({'a': {'x': None}}, {'a': {}}, ['x']) == 0
expect_value_error(lambda: m.document_accuracy({}, {}, ['x']))

assert m.frame_rms([0, 0, 3, 4], 2, 2) == [0.0, math.sqrt(12.5)]
assert m.vad_mask([0.0, 0.5, 1.0], 0.5) == [False, False, True]
expect_value_error(lambda: m.frame_rms([1, 2], 3, 1))
expect_value_error(lambda: m.frame_rms([1, float('nan')], 2, 1))
expect_value_error(lambda: m.vad_mask([], 0))
expect_value_error(lambda: m.vad_mask([0.5], -1))
assert m.word_error_rate(
    'счёт оплачен сегодня', 'счёт отправлен сегодня'
) == (1 / 3, (1, 0, 0))
assert m.word_error_rate('a b', 'a b extra') == (0.5, (0, 0, 1))
assert m.word_error_rate('a b', '') == (1.0, (0, 2, 0))
expect_value_error(lambda: m.word_error_rate('', 'слово'))

mode = 'answers' if options.answers else 'student'
print('PASS:', source.parent.parent.name, mode)
