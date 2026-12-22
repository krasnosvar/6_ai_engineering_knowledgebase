def validate_action(action):
    """Проверить схему и полномочия вызова read_metrics для сервиса demo."""
    raise NotImplementedError("TODO: строгая проверка схемы и полномочий")


def may_continue(steps, limit, cancelled):
    """Вернуть True, если задача не отменена и шагов сделано меньше limit."""
    raise NotImplementedError("TODO: контроль отмены и бюджета шагов агента")


def handle_jsonrpc(request, tools, allowed):
    """Обработать JSON-RPC запрос tools/list и tools/call по политике хоста."""
    raise NotImplementedError("TODO: обработчик JSON-RPC с allowlist")


def agent_tokens(system, per_step, steps):
    """Посчитать сумму входных токенов одного агента за steps шагов."""
    raise NotImplementedError("TODO: расход входных токенов цикла агента")


def multi_agent_cost(system, per_step, steps, workers, summary):
    """Посчитать входные токены оркестратора и workers агентов-исполнителей."""
    raise NotImplementedError("TODO: расход токенов мультиагентной схемы")
