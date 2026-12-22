import math


def frame_rms(signal, frame_size, hop_size):
    if type(frame_size) is not int or type(hop_size) is not int:
        raise ValueError("Размер кадра и шаг должны быть целыми числами")
    if frame_size < 1 or hop_size < 1 or len(signal) < frame_size:
        raise ValueError("Нужен сигнал не короче положительного кадра")
    if not all(type(value) in (int, float) and math.isfinite(value)
               for value in signal):
        raise ValueError("Сигнал должен содержать конечные числа")
    energies = []
    for start in range(0, len(signal) - frame_size + 1, hop_size):
        frame = signal[start:start + frame_size]
        energies.append(
            math.sqrt(sum(value ** 2 for value in frame) / frame_size)
        )
    return energies


def vad_mask(energies, threshold):
    if (type(threshold) not in (int, float) or not math.isfinite(threshold)
            or threshold < 0):
        raise ValueError("Порог должен быть конечным неотрицательным числом")
    if not energies or not all(
        type(value) in (int, float) and math.isfinite(value) and value >= 0
        for value in energies
    ):
        raise ValueError("Энергии должны быть непустыми конечными числами")
    return [value > threshold for value in energies]


def word_error_rate(reference, hypothesis):
    ref = reference.casefold().split()
    hyp = hypothesis.casefold().split()
    if not ref:
        raise ValueError("Эталонная фраза должна содержать слова")
    rows, columns = len(ref) + 1, len(hyp) + 1
    distance = [[0] * columns for _ in range(rows)]
    back = [[""] * columns for _ in range(rows)]
    for i in range(1, rows):
        distance[i][0], back[i][0] = i, "D"
    for j in range(1, columns):
        distance[0][j], back[0][j] = j, "I"
    for i in range(1, rows):
        for j in range(1, columns):
            same = ref[i - 1] == hyp[j - 1]
            choices = [
                (distance[i - 1][j] + 1, "D"),
                (distance[i][j - 1] + 1, "I"),
                (distance[i - 1][j - 1] + int(not same),
                 "M" if same else "S"),
            ]
            distance[i][j], back[i][j] = min(choices)
    sub = delete = insert = 0
    i, j = len(ref), len(hyp)
    while i or j:
        operation = back[i][j]
        if operation == "S":
            sub += 1
            i -= 1
            j -= 1
        elif operation == "D":
            delete += 1
            i -= 1
        elif operation == "I":
            insert += 1
            j -= 1
        else:
            i -= 1
            j -= 1
    return (sub + delete + insert) / len(ref), (sub, delete, insert)


def conv_output_size(size, kernel, padding=0, stride=1):
    """Выходной размер стороны после свёртки: floor((in + 2*p - k) / s) + 1."""
    for v in (size, kernel, padding, stride):
        if type(v) is not int:
            raise ValueError("Параметры свёртки должны быть целыми числами")
    if size < 1 or kernel < 1 or padding < 0 or stride < 1:
        raise ValueError("Недопустимые границы параметров свёртки")
    if size + 2 * padding < kernel:
        raise ValueError("Ядро больше изображения даже с учётом padding")
    return (size + 2 * padding - kernel) // stride + 1


def area(box):
    x1, y1, x2, y2 = box
    return (x2 - x1) * (y2 - y1)


def iou(a, b):
    for box in (a, b):
        if len(box) != 4 or not all(
                type(v) in (int, float) and math.isfinite(v) for v in box):
            raise ValueError("Рамка должна содержать 4 конечных числа")
        x1, y1, x2, y2 = box
        if x2 <= x1 or y2 <= y1:
            raise ValueError("Правый/нижний край должен быть строго больше")

    overlap_x = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    overlap_y = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    intersection = overlap_x * overlap_y
    return intersection / (area(a) + area(b) - intersection)


def document_accuracy(truth, pred, fields):
    if not truth or not fields:
        raise ValueError("Эталоны и список полей не могут быть пустыми")

    correct = 0
    for doc_id, true_row in truth.items():
        if doc_id not in pred:
            continue
        predicted_row = pred[doc_id]
        all_fields_match = True
        for k in fields:
            if (k not in true_row or k not in predicted_row
                    or predicted_row[k] != true_row[k]):
                all_fields_match = False
                break
        if all_fields_match:
            correct += 1
    return correct / len(truth)
