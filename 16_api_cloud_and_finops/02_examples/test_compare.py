"""Имитация всех ответов. Любой реальный HTTP-запрос считается ошибкой."""
from contextlib import redirect_stderr
from datetime import date
from decimal import Decimal
from importlib import import_module
from io import StringIO
from unittest.mock import patch

api = import_module("01_compare")
content = {"type": "text", "text": "ACCESS"}
usage = {"input_tokens": 12, "output_tokens": 2}
fixtures = {
    "openai": {"usage": usage, "output": [
        {"type": "message", "content": [dict(content, type="output_text")]}]},
    "anthropic": {"usage": usage, "content": [content]},
    "google": {"usageMetadata": {"promptTokenCount": 12, "totalTokenCount": 14},
               "candidates": [{"content": {"parts": [content]}}]},
}
with patch.object(api, "HTTPSConnection") as network:
    for name, result in fixtures.items():
        assert api.usage(name, result) == (12, 2, "ACCESS")
        with patch.object(api, "send", return_value=result) as fake:
            api.main([name])
            api.main([name, "--dry-run"])
            paid = [name, "--allow-paid", "--model", "demo", "--checked",
                    date.today().isoformat()]
            for options in ([], ["--rates", "99", "99"],
                            ["--rates", "NaN", "1"], ["--rates", "1", "-1"]):
                try:
                    with redirect_stderr(StringIO()):
                        api.main(paid + options)
                except (SystemExit, ValueError):
                    continue
                raise AssertionError("Опасный запуск")
            fake.assert_not_called()
            api.main(paid + ["--rates", "1", "4"])
            fake.assert_called_once()
    network.assert_not_called()
assert api.estimate([Decimal(1), Decimal(4)]) == Decimal(".000896")
print("PASS")
