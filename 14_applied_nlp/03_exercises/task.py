def bm25_tf(f, length, avg):
    """Множитель частоты при k=1.2 и b=0.75. Проверьте 0 <= f <= length и
    avg > 0."""
    raise NotImplementedError("Реализуйте bm25_tf")


def spans(tags):
    """Верните список (начало, конец, тип) по BIO. Отвергните продолжение
    без начала. Конец не входит."""
    raise NotImplementedError("Реализуйте spans")


def entity_f1(gold, pred):
    """F1 по множествам точных интервалов с типами. Для двух пустых
    множеств примите 1."""
    raise NotImplementedError("Реализуйте entity_f1")
