def conv_output_size(size, kernel, padding=0, stride=1):
    """Посчитать выходной размер одной стороны карты признаков Conv2d."""
    raise NotImplementedError("TODO: размер выхода свёрточного слоя")


def iou(a, b):
    """Посчитать Intersection over Union двух рамок (x1, y1, x2, y2)."""
    raise NotImplementedError("TODO: площадь пересечения к площади объединения")


def document_accuracy(truth, pred, fields):
    """Вернуть долю документов, где все обязательные поля совпали с эталоном."""
    raise NotImplementedError("TODO: доля полностью верных документов")


def frame_rms(signal, frame_size, hop_size):
    """Вернуть RMS всех полных перекрывающихся кадров сигнала."""
    raise NotImplementedError("TODO: RMS кадров аудиосигнала")


def vad_mask(energies, threshold):
    """Пометить кадры, RMS которых выше порога энергии."""
    raise NotImplementedError("TODO: простая VAD-маска по энергии")


def word_error_rate(reference, hypothesis):
    """Вернуть WER и числа замен, удалений и вставок после casefold/split."""
    raise NotImplementedError("TODO: WER через расстояние Левенштейна")
