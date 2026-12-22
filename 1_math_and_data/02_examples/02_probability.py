"""CPU, stdlib: редкие сбои и точность тревог.

Симуляция примера из урока 1_math_and_data/01_theory/09_probability.md:
сбоев 1%, детектор замечает 90% сбоев и ложно тревожит на 5% исправных запросов.
"""
import random

# Если пришло 100 тревог, сколько раз действительно был сбой?
# Соберём числа, которые для реального сервиса пришлось бы брать из журнала.
# Фиксированное зерно: на той же версии Python числа повторяются.
rng = random.Random(42)

# Четыре исхода: TP - тревога при сбое, FP - тревога без сбоя,
# FN - сбой без тревоги, TN - нет ни сбоя, ни тревоги.
tp = fp = fn = tn = 0
failure_rate = 0.01
for _ in range(100_000):
    # random() даёт число от 0 включительно до 1 исключительно.
    # Первое число определяет реальность, второе решает, заметит ли её датчик.
    failure = rng.random() < failure_rate
    alarm_probability = 0.9 if failure else 0.05
    alarm = rng.random() < alarm_probability
    if failure and alarm:
        tp += 1
    elif alarm:
        fp += 1
    elif failure:
        fn += 1
    else:
        tn += 1

precision = tp / (tp + fp)   # доля настоящих сбоев среди тревог
recall = tp / (tp + fn)      # доля пойманных сбоев
# В расчёте на все запросы будет 0.009 верных тревог и 0.0495 ложных.
# В знаменателе оставляем только те запросы, на которые пришла тревога.
true_alarm = 0.9 * failure_rate
false_alarm = 0.05 * (1 - failure_rate)
expected_precision = true_alarm / (true_alarm + false_alarm)

print({"TP": tp, "FP": fp, "FN": fn, "TN": tn})
print(f"precision={precision:.3f}; recall={recall:.3f}")
print(f"ожидаемая precision по формуле Байеса: {expected_precision:.3f}")
# Из-за случайности допускаем отклонение до двух процентных пунктов.
assert abs(precision - expected_precision) < 0.02
