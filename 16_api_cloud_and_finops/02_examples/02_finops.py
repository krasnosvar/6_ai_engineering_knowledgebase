"""CPU. Условные USD. Считаем успешные задачи с учётом повторов."""
from decimal import Decimal as D

# 600 обычных входных, 400 прочитано из кеша, 100 выходных.
cheap = (600*D("1") + 400*D(".25") + 100*D("4")) / 1_000_000
premium = cheap * 5
routed = cheap*D(".9") + premium*D(".1")
agent = 3*routed + D(".0002")  # Три шага и поиск один раз.
batch = cheap * D(".5")  # Отдельный сценарий с условной скидкой.
monthly = 10000*agent + D("3")  # Индекс оплачивается весь месяц.
print("Вызов, batch, агент, месяц", cheap, batch, agent, monthly)
assert monthly == D("51.20")
# Свой ускоритель заменяет только генерацию, поиск и индекс остаются.
saving = 3*routed - D(".001")
threshold = D("90") / saving
print("Порог задач за месяц", threshold.to_integral_value(rounding="ROUND_UP"))
assert 24861 < threshold < 24862
