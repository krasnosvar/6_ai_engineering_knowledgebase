def parse_ticket(raw):
    """Разобрать JSON обращения и строго проверить поля ticket_id и label.

    Неверный JSON, лишние/пропущенные поля или неверные значения - ValueError.
    """
    raise NotImplementedError("TODO: строгий разбор JSON-контракта обращения")


def remaining_tokens(limit, input_tokens, reserved_output):
    """Вернуть остаток окна контекста: limit - input_tokens - reserved_output.

    Отрицательные/нецелые входы (включая bool) или переполнение - ValueError.
    """
    raise NotImplementedError("TODO: расчёт остатка бюджета контекста")


def call_cost(input_tokens, output_tokens, cached_tokens, prices):
    """Посчитать стоимость вызова с учётом закэшированной части входа.

    Цены в prices заданы за 1 000 000 токенов; неверные входы - ValueError.
    """
    raise NotImplementedError("TODO: стоимость вызова с prompt caching")


def wrap_untrusted(text, tag):
    """Обернуть недоверенный текст в <tag>...</tag>, обезвредив закрывающий тег.

    Неверный тип текста или не-ASCII/не-строчное имя тега - ValueError.
    """
    raise NotImplementedError("TODO: безопасные разделители для данных")


def weights_memory_gb(params, bits):
    """Оценить объём памяти только под веса модели в десятичных ГБ (10**9 байт).

    Неположительные или нецелые аргументы (включая bool) - ValueError.
    """
    raise NotImplementedError("TODO: оценка памяти весов модели")
