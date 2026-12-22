def slice_accuracy(rows):
    """Доля верных ответов (accuracy) отдельно для каждого среза."""
    if not rows:
        raise ValueError("Нужен непустой набор проверок")
    counts = {}     # срез -> сколько строк
    successes = {}  # срез -> сколько верных
    for row in rows:
        if type(row["correct"]) is not bool:
            raise ValueError("Поле correct должно быть типа bool")
        key = row["slice"]
        counts[key] = counts.get(key, 0) + 1
        successes[key] = successes.get(key, 0) + row["correct"]
    return {key: successes[key] / n for key, n in counts.items()}


def citations_allowed(cited_ids, context_ids):
    """True, если каждый процитированный ID был в переданном контексте."""
    return set(cited_ids) <= set(context_ids)


def position_bias_check(verdicts_ab, verdicts_ba):
    """Согласованность вердиктов судьи при двух порядках показа A и B."""
    if not verdicts_ab or len(verdicts_ab) != len(verdicts_ba):
        raise ValueError("Нужны непустые списки вердиктов одинаковой длины")
    for verdict in verdicts_ab + verdicts_ba:
        if verdict not in ("A", "B"):
            raise ValueError("Вердикт должен быть 'A' или 'B'")
    consistent = sum(1 for ab, ba in zip(verdicts_ab, verdicts_ba) if ab == ba)
    first_wins = verdicts_ab.count("A") + verdicts_ba.count("B")
    return {
        "consistent": consistent,
        "inconsistent": len(verdicts_ab) - consistent,
        "first_wins": first_wins,
    }


def judge_calibration(human, judge):
    """Agreement, kappa и ложные одобрения судьи; 1 - «да», 0 - «нет»."""
    if not human or len(human) != len(judge):
        raise ValueError("Нужны непустые списки меток одинаковой длины")
    for label in human + judge:
        if type(label) is not int or label not in (0, 1):
            raise ValueError("Метки должны быть целыми 0 или 1")
    n = len(human)
    p_o = sum(h == j for h, j in zip(human, judge)) / n  # наблюдаемое
    ph, pj = sum(human) / n, sum(judge) / n              # доли «да»
    p_e = ph * pj + (1 - ph) * (1 - pj)                  # случайное
    if p_e == 1:
        raise ValueError("Kappa не определена: все оценки одного класса")
    false_ok = sum(h == 0 and j == 1 for h, j in zip(human, judge))
    return {
        "agreement": p_o,
        "kappa": (p_o - p_e) / (1 - p_e),
        "false_approvals": false_ok,
    }


def guard_tool_call(call, allowlist, needs_approval):
    """Решение кода по вызову инструмента: 'allow', 'confirm' или 'deny'."""
    if not set(needs_approval) <= set(allowlist):
        raise ValueError("needs_approval должен быть подмножеством allowlist")
    tool = call.get("tool")
    if type(tool) is not str:
        raise ValueError("Поле tool должно быть строкой")
    if tool not in allowlist:
        return "deny"
    if tool in needs_approval:
        return "confirm"
    return "allow"
