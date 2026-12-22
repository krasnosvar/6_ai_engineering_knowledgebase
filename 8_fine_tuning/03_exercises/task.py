def answer_labels(prompt_ids, answer_ids, pad_to):
    """Вернуть метки длины pad_to: -100 на prompt и padding, ID на ответе."""
    raise NotImplementedError("TODO: маска меток SFT только на токенах ответа")


def lora_parameters(in_features, out_features, rank):
    """Посчитать число обучаемых параметров матриц A и B одного слоя LoRA."""
    raise NotImplementedError("TODO: число параметров низкоранговой поправки")


def quantize_4bit_group(values):
    """Квантовать группу весов на 16 равномерных уровней [-1, 1] с масштабом.

    Вернуть (scale, codes, restored); пустой или неконечный вход - ValueError.
    """
    raise NotImplementedError("TODO: групповая 4-битная квантизация и возврат")


def dpo_loss(logp_w, logp_ref_w, logp_l, logp_ref_l, beta):
    """Посчитать потерю DPO -ln sigma(beta * margin) на одной паре ответов.

    Положительные logp, неконечные числа или beta <= 0 - ValueError.
    """
    raise NotImplementedError("TODO: потеря DPO по логарифмам вероятности")
