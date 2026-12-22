"""Многошаговый цикл агента на CPU: вызов -> роль tool -> сжатие памяти.

Показывает полный обмен сообщениями (assistant с tool_calls -> исполнитель ->
сообщение роли tool с тем же tool_call_id -> следующий шаг модели) и сжатие
старых наблюдений без потери структурированных фактов и runbook_entry_id.
"""
import json

ALLOWED_SERVICES = {"demo"}


def execute_tool(name, arguments):
    """Проверяет полномочия и возвращает результат диагностической функции."""
    if name == "read_metrics":
        svc = arguments.get("service")
        if svc not in ALLOWED_SERVICES:
            raise ValueError(f"Сервис {svc!r} не разрешён")
        return {"service": svc, "error_rate": 0.18, "db_pool_exhausted": True}
    if name == "read_runbook":
        topic = arguments.get("topic")
        if topic != "db_pool":
            raise ValueError("Неизвестный раздел runbook")
        return {"topic": "db_pool", "action": "увеличить пул или снизить лимит",
                "runbook_entry_id": "db-pool-42"}
    raise ValueError(f"Неизвестный инструмент: {name}")


def scripted_model(messages):
    """Учебная замена LLM: выбирает следующий шаг по накопленным наблюдениям."""
    tool_msgs = [m for m in messages if m["role"] == "tool"]
    if len(tool_msgs) == 0:
        return {"role": "assistant", "tool_calls": [{
            "id": "call_1",
            "name": "read_metrics",
            "arguments": {"service": "demo"},
        }]}
    if len(tool_msgs) == 1:
        return {"role": "assistant", "tool_calls": [{
            "id": "call_2",
            "name": "read_runbook",
            "arguments": {"topic": "db_pool"},
        }]}
    # Читаем оба наблюдения. Справочник даёт совет, действий не выполняем.
    metrics, entry = [json.loads(m["content"]) for m in tool_msgs]
    hypothesis = ("возможно, исчерпан пул БД" if metrics["db_pool_exhausted"]
                  else "причина пока неизвестна")
    return {
        "role": "assistant",
        "content": (f'{metrics["service"]}: error_rate={metrics["error_rate"]}, '
                    f'{hypothesis}. См. {entry["runbook_entry_id"]}.'),
    }


def compact_history(messages, structured_state):
    """Сжимает сырые ответы tool, сохраняя ограничения и runbook_entry_id."""
    kept = [messages[0], messages[1]]  # system и исходный вопрос пользователя
    kept.append({
        "role": "system",
        "content": "Сводка прошлых шагов: " + json.dumps(
            structured_state, ensure_ascii=False),
    })
    kept.append(messages[-1])          # финальный ответ или последнее событие
    return kept


def run_agent(question, max_steps=4):
    messages = [
        {"role": "system", "content": "Диагностируй только сервис demo."},
        {"role": "user", "content": question},
    ]
    state = {"allowed_services": sorted(ALLOWED_SERVICES), "runbook_entry_ids": []}

    for step in range(1, max_steps + 1):
        reply = scripted_model(messages)
        messages.append(reply)
        if "tool_calls" not in reply:
            compacted = compact_history(messages, state)
            return "completed", step, reply["content"], compacted

        for call in reply["tool_calls"]:
            obs = execute_tool(call["name"], call["arguments"])
            if "runbook_entry_id" in obs:
                state["runbook_entry_ids"].append(obs["runbook_entry_id"])
            # Результат возвращается модели сообщением роли tool с тем же id.
            messages.append({
                "role": "tool",
                "tool_call_id": call["id"],
                "content": json.dumps(obs, ensure_ascii=False),
            })
    return "budget_exhausted", max_steps, "", messages


if __name__ == "__main__":
    status, steps, answer, short_msgs = run_agent("Почему растут ошибки demo?")
    assert status == "completed" and steps == 3
    assert "db-pool-42" in short_msgs[2]["content"]
    assert "db-pool-42" in answer and "0.18" in answer
    assert run_agent("Проверка лимита", max_steps=2)[0] == "budget_exhausted"
    print(f"статус={status}, шагов={steps}")
    print("ответ:", answer)
    print("сообщений после сжатия памяти:", len(short_msgs))
