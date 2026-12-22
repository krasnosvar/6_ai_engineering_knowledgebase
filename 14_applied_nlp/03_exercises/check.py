"""Проверка заготовки или образца через --answers."""
import argparse
import importlib.util
from pathlib import Path

import numpy as np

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


assert np.isclose(m.bm25_tf(1, 3, 3), 1)
assert m.bm25_tf(2, 4, 2) < m.bm25_tf(2, 2, 2)
expect_value_error(lambda: m.bm25_tf(1, 1, 0))

assert m.spans(["B-X", "I-X", "B-X"]) == [(0, 2, "X"), (2, 3, "X")]
assert m.spans(["O"]) == []
for bad in [["I-X"], ["B-X", "O", "I-X"], ["B-X", "I-Y"]]:
    expect_value_error(lambda: m.spans(bad))

assert m.entity_f1(set(), set()) == 1
assert m.entity_f1({(0, 2, "X")}, {(0, 1, "X")}) == 0
assert m.entity_f1({1, 2}, {2, 3, 4}) == .4

print("PASS", path.name)
