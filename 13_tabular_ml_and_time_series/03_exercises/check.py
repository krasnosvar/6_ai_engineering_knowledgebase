"""Проверка упражнений: без аргумента - task.py, --answers - решение."""
import argparse
import importlib.util
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--answers", action="store_true")
args = parser.parse_args()
base = Path(__file__).resolve().parent
if args.answers:
    path = base.parent / "04_exercises_answers/solution.py"
else:
    path = base / "task.py"
spec = importlib.util.spec_from_file_location("student", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def rejects(call):
    try:
        call()
    except ValueError:
        return
    raise AssertionError("Ожидался ValueError для неверного ввода")


assert module.make_lags([10, 20, 30, 40], 2) == (
    [[10, 20], [20, 30]], [30, 40]
)
assert module.make_lags([5, 6, 7], 1) == ([[5], [6]], [6, 7])
assert module.time_split([0, 1, 2, 3, 4], 2) == ([0, 1, 2], [3, 4])
assert module.time_split(["a", "b"], 1) == (["a"], ["b"])
rejects(lambda: module.make_lags([1, 2], 0))
rejects(lambda: module.make_lags([1, 2], 2))
rejects(lambda: module.make_lags([1, 2], True))
rejects(lambda: module.time_split([], 1))
rejects(lambda: module.time_split([1, 2], 2))
rejects(lambda: module.time_split([1, 2], 1.5))
print("PASS: лаги и временное разбиение")
