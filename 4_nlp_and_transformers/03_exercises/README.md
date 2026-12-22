# Устойчивая нормализация и причинное внимание

Профиль CPU, только стандартная библиотека Python, без весов и сети.
Ориентир: 2-3 часа вместе с экспериментом.

## Задание 1. Устойчивый softmax

**Тема:** softmax из [урока о
нейроне](../../3_neural_networks/01_theory/01_neurons_and_backprop.md),
который используется в [attention](../01_theory/02_attention.md).

**Дано:** список конечных чисел `values` - оценки (logits).

**Сделать:** функцию `softmax(values)` в `task.py`, которая возвращает
список долей той же длины с суммой 1. Используй `math.exp`, без NumPy, и
вычитай максимум перед экспонентой, чтобы `1000` не давал `OverflowError`.

**Ожидаемые ValueError:** пустой список; нечисловой вход (`bool`); значение
`inf`, `-inf` или `nan` (проверка - `math.isfinite`). Примечание: здесь мы
проверяем базовый `softmax` для конечных оценок; как объединить его с маской
будущего без передачи `-inf` внутрь, покажет задание 3.

## Задание 2. Причинная маска

**Тема:** causal mask из [урока об attention](../01_theory/02_attention.md).

**Дано:** целое число позиций `length`.

**Сделать:** функцию `causal_allowed(length)` в `task.py`. Она возвращает
квадратный список списков `bool`: в строке `i` значение `True` у столбцов
`j <= i` (себя и прошлое видно), `False` - у будущих.

**Ожидаемые ValueError:** `length` меньше 1 или не целое число (`True` тоже
даёт `ValueError`, так как `bool` - подкласс `int`: проверяй
`type(length) is not int`).

## Задание 3. Веса attention с причинной маской

**Тема:** соединение `softmax` и `causal_allowed` из [урока об
attention](../01_theory/02_attention.md).

**Дано:** квадратный список списков конечных чисел `scores` размера `(T, T)` -
сырые оценки сходства между позициями до маскирования.

**Сделать:** функцию `causal_attention_weights(scores)` в `task.py`. В каждой
строке `i` примени свой `softmax` только к разрешённому префиксу `0..i` (где
`causal_allowed` даёт `True`), а будущим позициям `j > i` поставь вес `0.0`.
Так первая позиция `i=0` всегда получает веса `[1.0, 0.0, ...]`, даже если в
будущем столбце стояла оценка `99.0`.

**Ожидаемые ValueError:** пустая или неквадратная таблица, неконечные числа
или `bool` среди оценок.

## Задание 4. Эксперимент с головами и маской

**Тема:** [блок Transformer](../01_theory/03_transformer_block.md) и
[обучение языковой модели](../01_theory/04_architectures_and_lm_training.md).

**Сделать:** в копии
[03_tiny_transformer.py](../02_examples/03_tiny_transformer.py) измени число
голов так, чтобы `d_model=32` делилось на него, и сравни конечный loss. Затем
замени `src_mask=mask` на `src_mask=None` и заранее предскажи, какая строка
упадёт. Ожидаемо - `assert torch.allclose(...)` после обучения: без маски
ранние позиции видят изменённый последний символ, и их предсказания меняются.
Результат оформи по [шаблону](../../other/experiment_template.md).

## Как проверить задания 1-3

Пиши решение в [task.py](task.py), не меняя имён функций. Затем из корня:

```bash
uv run python 4_nlp_and_transformers/03_exercises/check.py
```

Успех - строка `PASS: 4_nlp_and_transformers student`. Если исключения или
проверка типов пока незнакомы, см. уроки про
[исключения](https://github.com/krasnosvar/4_python_my_knowledgebase/blob/main/1_python/1_python_fundamentals/07_exceptions/01_theory/01_exceptions.md)
и [типы](https://github.com/krasnosvar/4_python_my_knowledgebase/blob/main/1_python/1_python_fundamentals/01_variables_and_types/01_theory/01_variables_and_types.md).

[Решения](../04_exercises_answers/README.md) открывай после самостоятельной
попытки.
