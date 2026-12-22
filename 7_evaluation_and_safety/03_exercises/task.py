def slice_accuracy(rows):
    """Посчитать долю верных ответов отдельно по каждому срезу row['slice']."""
    raise NotImplementedError("TODO: точность отдельно по срезам набора")


def citations_allowed(cited_ids, context_ids):
    """Проверить, что каждый процитированный ID присутствовал в контексте."""
    raise NotImplementedError("TODO: проверка ссылок по переданному контексту")


def position_bias_check(verdicts_ab, verdicts_ba):
    """Сравнить вердикты судьи при прямом (AB) и обратном (BA) порядке."""
    raise NotImplementedError("TODO: проверка позиционного смещения судьи")


def judge_calibration(human, judge):
    """Посчитать agreement, kappa Коэна и число ложных одобрений судьи."""
    raise NotImplementedError("TODO: калибровка модели-судьи по человеку")


def guard_tool_call(call, allowlist, needs_approval):
    """Вернуть решение 'allow', 'confirm' или 'deny' для вызова инструмента."""
    raise NotImplementedError("TODO: проверка вызова инструмента по политике")
