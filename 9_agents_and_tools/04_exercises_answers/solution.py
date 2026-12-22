def validate_action(action):
    """Возвращает аргументы, только если действие в точности разрешено."""
    if (not isinstance(action, dict)
            or set(action) != {"tool", "arguments"}):
        raise ValueError("Неверная схема действия")
    if action["tool"] != "read_metrics":
        raise ValueError("Запрещённый инструмент")
    args = action["arguments"]
    if (not isinstance(args, dict) or set(args) != {"service"}
            or args["service"] != "demo"):
        raise ValueError("Недопустимые аргументы")
    return args


def may_continue(steps, limit, cancelled):
    """True, только если бюджет шагов не исчерпан и задачу не отменили."""
    if (type(steps) is not int or type(limit) is not int
            or type(cancelled) is not bool):
        raise ValueError("Неверные типы параметров бюджета")
    if steps < 0 or limit < 1:
        raise ValueError("Некорректные границы бюджета")
    return steps < limit and not cancelled


def handle_jsonrpc(request, tools, allowed):
    """Отвечает на JSON-RPC запрос в стиле MCP с учётом политики хоста."""
    if not isinstance(request, dict) or request.get("jsonrpc") != "2.0":
        raise ValueError("Некорректный запрос JSON-RPC")
    if "id" not in request or not isinstance(request.get("method"), str):
        raise ValueError("Отсутствует id или строковый method")
    params = request.get("params", {})
    if not isinstance(params, dict):
        raise ValueError("Поле params должно быть словарём")
    rid = request["id"]

    def ok(result):
        return {"jsonrpc": "2.0", "id": rid, "result": result}

    def error(code, message):
        return {"jsonrpc": "2.0", "id": rid,
                "error": {"code": code, "message": message}}

    if request["method"] == "tools/list":
        return ok({"tools": sorted(n for n in tools if n in allowed)})
    if request["method"] != "tools/call":
        return error(-32601, "Method not found")

    name, arguments = params.get("name"), params.get("arguments")
    if not isinstance(name, str) or not isinstance(arguments, dict):
        return error(-32602, "Invalid params")
    if name not in allowed:
        return error(-32000, "Tool not allowed")
    if name not in tools:
        return error(-32602, "Unknown tool")
    tool = tools[name]
    try:
        text = tool(arguments)
    except ValueError as exc:
        return ok({"isError": True,
                   "content": [{"type": "text", "text": str(exc)}]})
    return ok({"isError": False, "content": [{"type": "text", "text": text}]})


def check_positive(*values):
    """ValueError, если хоть одно значение не положительное целое."""
    for v in values:
        if type(v) is not int or v < 1:
            raise ValueError("Нужны положительные целые числа")


def agent_tokens(system, per_step, steps):
    """Входные токены одного агента за steps шагов (формула урока)."""
    check_positive(system, per_step, steps)
    return system * steps + per_step * (steps * (steps - 1) // 2)


def multi_agent_cost(system, per_step, steps, workers, summary):
    """Оркестратор (план и итог) плюс workers исполнителей по steps шагов."""
    check_positive(system, per_step, steps, workers, summary)
    workers_total = workers * agent_tokens(system, per_step, steps)
    plan = system
    final = system + workers * summary
    return workers_total + plan + final
