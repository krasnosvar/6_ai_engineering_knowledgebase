import math


def _is_token_id(value):
    return type(value) is int and value >= 0


def _is_real(value):
    return (type(value) is not bool
            and isinstance(value, (int, float))
            and math.isfinite(value))


def answer_labels(prompt_ids, answer_ids, pad_to):
    """Метки для loss: -100 на prompt и padding, ID токенов на месте ответа."""
    if not prompt_ids or not answer_ids:
        raise ValueError("Списки prompt и answer должны быть непустыми")
    if type(pad_to) is not int or pad_to < len(prompt_ids) + len(answer_ids):
        raise ValueError("pad_to должен быть целым не меньше суммы длин")
    if not all(_is_token_id(v) for v in prompt_ids + answer_ids):
        raise ValueError("Некорректные ID токенов")
    padding = pad_to - len(prompt_ids) - len(answer_ids)
    return [-100] * len(prompt_ids) + list(answer_ids) + [-100] * padding


def lora_parameters(in_features, out_features, rank):
    """A: rank * in_features, B: out_features * rank."""
    for value in (in_features, out_features, rank):
        if type(value) is not int or value < 1:
            raise ValueError("Размеры и ранг должны быть положительными целыми")
    return rank * in_features + out_features * rank


def quantize_4bit_group(values):
    """Симметричный масштаб группы и 16 равномерных уровней [-1, 1] из урока."""
    if not values or not all(_is_real(v) for v in values):
        raise ValueError("Нужен непустой список конечных чисел")
    scale = float(max(abs(v) for v in values))
    if scale == 0.0:
        return 0.0, [0] * len(values), [0.0] * len(values)
    codes = []
    restored = []
    for v in values:
        norm = v / scale
        # Уровни -1 + 2*k/15 для k = 0..15; ищем ближайший целый номер k.
        k = int(round((norm + 1.0) * 15.0 / 2.0))
        k = max(0, min(15, k))
        level = -1.0 + 2.0 * k / 15.0
        codes.append(k)
        restored.append(level * scale)
    return scale, codes, restored


def dpo_loss(logp_w, logp_ref_w, logp_l, logp_ref_l, beta):
    """Потеря DPO: -ln sigma(beta * margin) по сдвигам от reference-модели."""
    logps = (logp_w, logp_ref_w, logp_l, logp_ref_l)
    if not all(_is_real(v) and v <= 0 for v in logps):
        raise ValueError("Логарифмы вероятностей должны быть конечными и <= 0")
    if not _is_real(beta) or beta <= 0:
        raise ValueError("Коэффициент beta должен быть конечным числом > 0")
    margin = (logp_w - logp_ref_w) - (logp_l - logp_ref_l)
    z = beta * margin
    # Устойчивое вычисление -ln(1 / (1 + exp(-z))) = ln(1 + exp(-z)).
    if z >= 0:
        return math.log1p(math.exp(-z))
    return -z + math.log1p(math.exp(z))
