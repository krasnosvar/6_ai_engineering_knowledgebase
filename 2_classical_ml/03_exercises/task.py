def binary_metrics(truth, pred):
    """Вернуть словарь precision, recall и f1 для бинарных меток 0 и 1.

    Пустые входы, разная длина или метки вне {0, 1} (включая bool) - ValueError.
    """
    raise NotImplementedError("TODO: precision, recall и F1 для бинарных меток")


def group_overlap(train_groups, test_groups):
    """Вернуть множество групп, попавших одновременно и в train, и в test."""
    raise NotImplementedError("TODO: поиск общих групп между выборками")
