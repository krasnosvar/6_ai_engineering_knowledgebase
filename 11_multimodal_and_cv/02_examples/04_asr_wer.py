"""Расчёт WER на искусственной паре строк, без ASR-модели."""


def word_error_rate(
    reference: str, hypothesis: str
) -> tuple[float, tuple[int, int, int]]:
    ref = reference.casefold().split()
    hyp = hypothesis.casefold().split()
    if not ref:
        raise ValueError("Эталон не должен быть пустым")

    # Строка 0 и столбец 0 нужны для пустых начал фраз.
    rows = len(ref) + 1
    columns = len(hyp) + 1
    distance = [[0] * columns for _ in range(rows)]
    back = [[""] * columns for _ in range(rows)]
    for i in range(1, rows):
        distance[i][0] = i
        back[i][0] = "D"
    for j in range(1, columns):
        distance[0][j] = j
        back[0][j] = "I"
    for i in range(1, rows):
        for j in range(1, columns):
            same = ref[i - 1] == hyp[j - 1]
            # D удаляет слово эталона, I вставляет слово гипотезы.
            # По диагонали M означает совпадение, S замену.
            options = [
                (distance[i - 1][j] + 1, "D"),
                (distance[i][j - 1] + 1, "I"),
                (distance[i - 1][j - 1] + int(not same), "M" if same else "S"),
            ]
            distance[i][j], back[i][j] = min(options)

    substitutions = deletions = insertions = 0
    i, j = len(ref), len(hyp)
    while i or j:
        operation = back[i][j]
        if operation == "S":
            substitutions += 1
            i -= 1
            j -= 1
        elif operation == "D":
            deletions += 1
            i -= 1
        elif operation == "I":
            insertions += 1
            j -= 1
        else:
            i -= 1
            j -= 1
    errors = substitutions + deletions + insertions
    return errors / len(ref), (substitutions, deletions, insertions)


def main() -> None:
    # Отдельно проверяем направление операций на фиксированных парах.
    assert word_error_rate("a b", "a")[1] == (0, 1, 0)
    assert word_error_rate("a", "a b")[1] == (0, 0, 1)
    assert word_error_rate("a b", "a c")[1] == (1, 0, 0)
    reference = "счёт оплачен сегодня"
    hypothesis = "счёт отправлен сегодня"
    wer, counts = word_error_rate(reference, hypothesis)
    assert sum(counts) == round(wer * len(reference.split()))
    print(f"WER: {wer:.3f}; substitutions/deletions/insertions: {counts}")
    print("Synthetic text only: no audio or speech model was used.")


if __name__ == "__main__":
    main()
