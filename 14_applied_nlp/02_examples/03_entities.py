"""CPU. Границы сущностей при разборе русской строки."""
import re

text = "Сбой в Нижнем Новгороде"
words = list(re.finditer(r"\w+", text))
tags = ["O", "O", "B-CITY", "I-CITY"]
start = tags.index("B-CITY")
end = start + 1
while end < len(tags) and tags[end] == "I-CITY":
    end += 1
# end указывает за последнее слово города. Берём конец слова end - 1.
# Метки слов [2:4] превратятся в позиции символов [7:23].
span = words[start].start(), words[end - 1].end()
print(span, text[slice(*span)])
assert text[slice(*span)] == "Нижнем Новгороде"
