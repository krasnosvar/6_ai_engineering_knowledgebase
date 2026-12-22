"""CPU. Ручной индекс с насыщением частоты."""
from math import log
from unicodedata import normalize

docs = ["Сброс пароля VPN", "Журнал VPN VPN VPN VPN", "Ремонт сети"]
# При индексации и поиске буквы должны приводиться к одной форме.
def tokenize(text):
    return normalize("NFC", text).casefold().split()


rows = [tokenize(d) for d in docs]
avg = sum(map(len, rows)) / len(rows)


def score(tokens, query, k=1.2, b=.75):
    total = 0.
    # Каждое слово запроса учитываем один раз. df считает документы,
    # f считает повторы внутри конкретного документа.
    for term in set(tokenize(query)):
        df = sum(term in row for row in rows)
        idf = log(1 + (len(rows) - df + .5) / (df + .5))
        f = tokens.count(term)
        total += idf * f * (k + 1) / (f + k * (1 - b + b * len(tokens)/avg))
    return total


assert tokenize("маи\u0306") == tokenize("МАЙ")
scores = [score(row, "пароля VPN") for row in rows]
print(scores)
assert scores[0] > scores[1] > scores[2]
