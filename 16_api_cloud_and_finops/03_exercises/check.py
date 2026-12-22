"""Проверка заготовки или образца через --answers."""
import argparse
import importlib.util
from pathlib import Path


parser = argparse.ArgumentParser()
parser.add_argument("--answers", action="store_true")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
path = (root / "04_exercises_answers/solution.py" if args.answers
        else root / "03_exercises/task.py")
spec = importlib.util.spec_from_file_location("student", path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def expect_value_error(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError("Ожидали ValueError")


assert m.reserve(10, 4, 2) == 2
assert m.reserve(8, 4, 2) == 0
for values in [(10, 4, 3), (1, 0, 2), (8, 2, -1), (1, True, 1),
               (5.5, 1, 1), (-2, 1, 1)]:
    expect_value_error(lambda: m.reserve(*values))

print("PASS", path.name)
