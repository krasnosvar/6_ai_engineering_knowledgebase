"""CPU. Учебные события после преобразования формата поставщика."""


def label(events):
    pieces = []
    for kind, value in events:
        if kind == "delta":
            pieces.append(value)
        elif kind == "done":
            result = "".join(pieces)
            if result in {"ACCESS", "PAYMENT"}:
                return result
            break
        else:
            break
    raise ValueError("Поток прерван либо нарушен контракт")


parts = [("delta", "ACC"), ("delta", "ESS")]
print(label(parts + [("done", "")]))
for broken in (parts, parts + [("error", "")], [("done", "")]):
    try:
        label(broken)
    except ValueError:
        continue
    raise AssertionError("Нельзя действовать по частичному ответу")
