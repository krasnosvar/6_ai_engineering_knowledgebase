def bm25_tf(f, length, avg):
    """Множитель частоты при k=1.2 и b=0.75. Проверьте 0 <= f <= length и
    avg > 0."""
    if not 0 <= f <= length or avg <= 0:
        raise ValueError
    return f*2.2 / (f + 1.2*(.25 + .75*length/avg))


def spans(tags):
    """Верните список (начало, конец, тип) по BIO. Отвергните продолжение
    без начала. Конец не входит."""
    out = []
    for i, tag in enumerate(tags):
        if tag == "O":
            continue
        prefix, _, kind = tag.partition("-")
        if not kind:
            raise ValueError
        if prefix == "B":
            out.append((i, i+1, kind))
        elif prefix == "I" and out and out[-1][1:] == (i, kind):
            out[-1] = (out[-1][0], i+1, kind)
        else:
            raise ValueError
    return out


def entity_f1(gold, pred):
    """F1 по множествам точных интервалов с типами. Для двух пустых
    множеств примите 1."""
    n = len(gold) + len(pred)
    return 2 * len(gold & pred) / n if n else 1.
