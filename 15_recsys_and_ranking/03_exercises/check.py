"""Проверка решений задания по метрикам top-K."""
import math
import sys
from pathlib import Path

if "--answers" in sys.argv:
    sys.path.insert(
        0, str(Path(__file__).resolve().parents[1] / "04_exercises_answers")
    )
    from solution import (
        average_precision_at_k,
        ndcg_at_k,
        precision_at_k,
        recall_at_k,
    )
else:
    from task import (
        average_precision_at_k,
        ndcg_at_k,
        precision_at_k,
        recall_at_k,
    )


recommended = ["a", "x", "b"]
relevant = {"a", "b"}
assert math.isclose(precision_at_k(recommended, relevant, 3), 2 / 3)
assert recall_at_k(recommended, relevant, 3) == 1.0
assert math.isclose(average_precision_at_k(recommended, relevant, 3), 5 / 6)
ideal = ndcg_at_k(["a", "b", "x"], relevant, 3)
reversed_order = ndcg_at_k(["x", "b", "a"], relevant, 3)
assert ideal == 1.0 and reversed_order < ideal
assert recall_at_k(recommended, set(), 3) == 0.0
assert precision_at_k(recommended, relevant, 1) == 1.0
for function in (
    precision_at_k,
    recall_at_k,
    average_precision_at_k,
    ndcg_at_k,
):
    try:
        function([], relevant, 3)
    except ValueError:
        pass
    else:
        raise AssertionError(f"{function.__name__} accepted empty results")
    for bad_k in (0, -1):
        try:
            function(recommended, relevant, bad_k)
        except ValueError:
            continue
        raise AssertionError(f"{function.__name__} accepted K={bad_k}")
    try:
        function(["a", "a"], relevant, 2)
    except ValueError:
        continue
    raise AssertionError(f"{function.__name__} accepted duplicates")
print("PASS: RecSys top-K metrics")
