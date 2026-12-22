"""Как увидеть на графиках то, что мы рассчитали в уроках 17, 21 и 25?

Начни с вызовов panel ниже. Каждый создаёт один рисунок из четырёх
графиков. При первом чтении можно пропустить оформление. Повторный
запуск заменяет три PNG в каталоге figures.
"""
from pathlib import Path

import matplotlib
import numpy as np

# Сохраняем файлы без открытия окон. Рисунки можно делать и без монитора.
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parents[1] / "figures"
OUT.mkdir(exist_ok=True)
blue, amber, dark = "#1263a5", "#bd5019", "#123044"
plt.rcParams.update({"font.size": 10, "text.color": dark,
                     "axes.spines.right": False, "axes.spines.top": False})


def panel(name, charts):
    fig, axes = plt.subplots(2, 2, figsize=(10, 6), layout="constrained")
    # Каждый график получает своё место, подписи осей и функцию рисования.
    for ax, (title, x, y, draw) in zip(axes.flat, charts, strict=True):
        ax.set(title=title, xlabel=x, ylabel=y)
        ax.grid(alpha=.18)
        draw(ax)
    fig.savefig(OUT / f"{name}.png", dpi=145)
    plt.close(fig)


def curves(ax, x, ys):
    # Пары (x, y) задают точки. Разные варианты опыта различаются цветом.
    for y, color, label in zip(ys, [blue, amber, dark], labels):
        ax.plot(x, y, color=color, label=label)
    ax.legend(frameon=False, fontsize=8)


def vectors(ax):
    for x, y, c in [(3, 1, blue), (1, 2, amber)]:
        ax.arrow(0, 0, x, y, width=.025, head_width=.15, color=c)
    ax.set(xlim=(-.1, 3.5), ylim=(-.1, 2.4), aspect="equal")


def pca(ax):
    x = np.array([[1., 1.1], [2., 1.7], [3., 3.2], [4., 4.]])
    center = x.mean(0)
    # Берём первое направление SVD и проецируем на него точки вокруг центра.
    v = np.linalg.svd(x - center, full_matrices=False)[2][0]
    proj = np.outer((x-center) @ v, v) + center
    ax.scatter(*x.T, color=amber)
    ax.plot(*proj.T, color=blue)
    ax.set_aspect("equal")


x = np.arange(6)
labels = ["w = 1", "w = 2"]
panel("geometry", [
    ("Направления", "Признак 1", "Признак 2", vectors),
    ("Наклон прямой", "x", "Прогноз", lambda a: curves(a, x, [x+1, 2*x+1])),
    ("Первая компонента", "Признак 1", "Признак 2", pca),
    ("Косинус и угол", "Градусы", "Сходство",
     lambda a: a.plot(np.cos(np.deg2rad(np.arange(181))), color=blue)),
])
w = np.linspace(-3, 3, 80)
epochs = np.arange(1, 16)
labels = ["Обучение", "Проверка"]


def steps(ax):
    # При потере w² обновление каждый раз умножает вес на 1 - 2 * rate.
    for rate, c in [(.04, dark), (.25, blue), (1.04, amber)]:
        ax.plot(epochs-1, 4*(1-2*rate)**(epochs-1), color=c, label=str(rate))
    ax.legend(ncol=3, fontsize=8, frameon=False)


def ridge(ax):
    # Минимум (w-2)^2 + λw².
    # Приравняв производную к нулю, получаем лучший вес 2 / (1 + λ).
    penalty = np.linspace(0, 5)
    ax.plot(penalty, 2/(1+penalty), color=blue)


panel("training", [
    ("Квадратичная потеря", "Вес", "L", lambda a: a.plot(w, w*w, color=blue)),
    ("Три размера шага", "Шаг", "Вес", steps),
    ("Переобучение (схема)", "Эпоха", "Потеря",
     lambda a: curves(a, epochs, [1/epochs, 1/epochs+.006*epochs**2])),
    ("Штраф за вес", "Сила штрафа", "Оптимальный вес", ridge),
])
rng = np.random.default_rng(42)
n = np.arange(1, 101)
labels = ["T = 0.5", "T = 1", "T = 2"]


def softmax(ax):
    # Делим одни оценки на три температуры и сравниваем доли классов.
    for i, t in enumerate([.5, 1, 2]):
        e = np.exp(np.array([0, -1, -2])/t)
        ax.bar(np.arange(3)+(i-1)*.24, e/e.sum(), .24,
               color=[blue, amber, dark][i], label=labels[i])
    ax.set_xticks([0, 1, 2])
    ax.legend(frameon=False)


# Как в уроке 23, получаем среднее по смене из 100 заявок.
# Число задержек умножаем на 10 минут и делим на 100, то есть делим на 10.
panel("stats", [
    ("Распределение среднего", "Среднее", "Частота",
     lambda a: a.hist(rng.binomial(100, .2, 5000)/10, bins=22, color=blue)),
    ("Стандартная ошибка", "Число примеров", "SE",
     lambda a: a.plot(n, 4/np.sqrt(n), color=blue)),
    ("Нелинейная зависимость", "x", "y",
     lambda a: a.scatter(w, w*w, color=amber, s=8)),
    ("Температура softmax", "Класс", "Вероятность", softmax),
])
print("Созданы geometry.png, training.png и stats.png")
