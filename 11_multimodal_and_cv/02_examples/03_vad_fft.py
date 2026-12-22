"""Синтетический сигнал для покадровой энергии, VAD и FFT."""
import numpy as np


def frame_rms(signal: np.ndarray, frame_size: int, hop_size: int) -> np.ndarray:
    values = []
    for start in range(0, len(signal) - frame_size + 1, hop_size):
        frame = signal[start:start + frame_size]
        values.append(np.sqrt(np.mean(frame ** 2)))
    return np.asarray(values)


def main() -> None:
    sample_rate = 8000
    time = np.arange(sample_rate * 0.6) / sample_rate
    signal = np.zeros_like(time)
    voiced = (time >= 0.2) & (time < 0.4)
    noisy = time >= 0.4
    signal[voiced] = 0.1 * np.sin(2 * np.pi * 440 * time[voiced])
    rng = np.random.default_rng(12)
    signal[noisy] = rng.normal(0, 0.01, noisy.sum())

    energies = frame_rms(signal, frame_size=160, hop_size=80)
    # Сравнение даёт по одному True или False на каждый из 59 кадров.
    active = energies > 0.03
    tone = signal[int(0.2 * sample_rate):int(0.4 * sample_rate)]
    windowed = tone[:400] * np.hanning(400)
    spectrum = np.abs(np.fft.rfft(windowed))
    frequencies = np.fft.rfftfreq(400, d=1 / sample_rate)
    # Пропускаем постоянную составляющую (индекс 0). Прибавляем 1,
    # чтобы вернуть индекс максимума к полной шкале частот.
    peak_hz = frequencies[1 + np.argmax(spectrum[1:])]
    print(f"VAD active frames: {active.sum()} / {len(active)}")
    print(f"Dominant tone frequency: {peak_hz:.0f} Hz")
    print("Synthetic signal only: no human speech was recognized.")


if __name__ == "__main__":
    main()
