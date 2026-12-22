"""Проверка упражнения. Без флага проверяет task.py, с --answers - эталон."""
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

spec = importlib.util.spec_from_file_location('student', source)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def expect_value_error(fn):
    """Вызывает fn() и требует, чтобы она бросила ValueError."""
    try:
        fn()
    except ValueError:
        return
    raise AssertionError('Expected ValueError')


# 1-2. Маска меток SFT и число параметров LoRA.
assert m.answer_labels([1, 2], [3, 4], 6) == [-100, -100, 3, 4, -100, -100]
assert m.lora_parameters(128, 64, 4) == 768

expect_value_error(lambda: m.answer_labels([1], [], 3))      # пустой ответ
expect_value_error(lambda: m.answer_labels([1], [2], 1))     # мало pad_to
expect_value_error(lambda: m.answer_labels([1], [True], 3))  # bool вместо ID
expect_value_error(lambda: m.lora_parameters(1, 2, 0))       # rank = 0

# 3. Групповая 4-битная квантизация: числа из таблицы урока 04.
scale, codes, restored = m.quantize_4bit_group([0.03, -0.06, 0.01, 0.045])
assert abs(scale - 0.06) < 1e-12
assert codes == [11, 0, 9, 13]
assert [round(v, 3) for v in restored] == [0.028, -0.06, 0.012, 0.044]
assert m.quantize_4bit_group([0.0, 0.0]) == (0.0, [0, 0], [0.0, 0.0])
expect_value_error(lambda: m.quantize_4bit_group([]))
expect_value_error(lambda: m.quantize_4bit_group([float('nan')]))
expect_value_error(lambda: m.quantize_4bit_group([True]))

# 4. Потеря DPO: таблица урока 05 (старт и после обучения).
assert abs(m.dpo_loss(-12, -12, -10, -10, 0.1) - math.log(2)) < 1e-12
assert abs(m.dpo_loss(-10, -12, -11, -10, 0.1) - 0.5543552444685271) < 1e-9
expect_value_error(lambda: m.dpo_loss(0.5, -1, -2, -2, 0.1))  # logp > 0
expect_value_error(lambda: m.dpo_loss(-1, -1, -2, -2, 0))     # beta <= 0
expect_value_error(lambda: m.dpo_loss(-1, -1, -2, -2, True))  # bool

mode = 'answers' if options.answers else 'student'
print('PASS:', source.parent.parent.name, mode)
