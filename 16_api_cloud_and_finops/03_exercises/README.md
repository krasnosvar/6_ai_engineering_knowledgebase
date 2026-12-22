# Самостоятельная практика

После уроков раздела заполните [task.py](task.py). Заготовка вызовет
`NotImplementedError` до реализации. Для некорректных входов из условия
ожидается `ValueError`. Из корня выполните обе команды, вторая проверяет
[разбор](../04_exercises_answers/README.md).

```bash
uv run python 16_api_cloud_and_finops/03_exercises/check.py
uv run python 16_api_cloud_and_finops/03_exercises/check.py --answers
```

## reserve

Все значения в целых микроцентах, кроме числа шагов count. Верни остаток
после резерва. Запрети отрицательный баланс, неположительные шаг и число
шагов, дроби, bool и перерасход.
