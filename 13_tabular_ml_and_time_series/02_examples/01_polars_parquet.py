"""Маленькая локальная EDA и round-trip CSV -> Parquet -> Polars."""
from pathlib import Path
from tempfile import TemporaryDirectory

import polars as pl


def main() -> None:
    rows = [
        {"client": "a", "plan": "basic", "age": 22, "churned": 0},
        {"client": "b", "plan": "pro", "age": 41, "churned": 1},
        {"client": "c", "plan": "basic", "age": 35, "churned": 0},
        {"client": "d", "plan": "pro", "age": 29, "churned": 1},
    ]
    with TemporaryDirectory() as temp:
        csv_path = Path(temp) / "customers.csv"
        parquet_path = Path(temp) / "customers.parquet"
        pl.DataFrame(rows).write_csv(csv_path)
        frame = pl.read_csv(csv_path)
        assert frame.height == 4
        print("schema:", frame.schema)
        # Для меток 0 и 1 среднее заодно даёт долю ушедших клиентов.
        print(frame.group_by("plan").agg(
            pl.len().alias("clients"), pl.col("churned").mean()
        ).sort("plan"))
        frame.write_parquet(parquet_path)
        restored = pl.read_parquet(parquet_path)
        assert restored.equals(frame)
        print("PASS: Parquet round-trip сохранён")


if __name__ == "__main__":
    main()
