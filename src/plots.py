import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt

from load_data import ROOT
from statistics_chess import percent


def save(fig, ax, name, title, x, y):
    ax.set_title(title, loc="left", pad=16, weight="bold", fontsize=15)
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.2)
    fig.savefig(ROOT / "charts" / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def draw_charts(games, months, popular):
    (ROOT / "charts").mkdir(exist_ok=True)
    blue = "#244b78"
    green = "#008679"
    fig, ax = plt.subplots(figsize=(10, 5))
    dates = sorted(months)
    ax.plot(dates, [len(months[d]) for d in dates], color=green, marker=".")
    ax.set_xticks(range(0, len(dates), max(1, len(dates) // 8)))
    ax.set_ylim(bottom=0)
    save(fig, ax, "months.png", "Партии в выборке по месяцам", "Месяц (UTC)", "Число партий")

    names = sorted(popular, key=lambda n: percent(popular[n], "white"))
    fig, ax = plt.subplots(figsize=(9, len(names) * 0.55 + 1))
    for offset, color, label, fill in [(-0.2, "white", "Белые", green), (0.2, "black", "Чёрные", blue)]:
        values = [percent(popular[n], color) for n in names]
        ax.barh([i + offset for i in range(len(names))], values, 0.38, color=fill, label=label)
    ax.set_yticks(range(len(names)), names)
    ax.set_xlim(0, 100)
    ax.legend()
    save(fig, ax, "openings.png", "Победы по дебютам · от 300 партий", "Доля всех партий дебюта, %", "Дебют")

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist([g["turns"] for g in games], bins=35, color=green, edgecolor="white")
    save(fig, ax, "turns.png", "Продолжительность партий", "Полуходы", "Число партий")

    fig, ax = plt.subplots(figsize=(7, 6))
    ax.scatter([g["white"] for g in games], [g["black"] for g in games], s=6, alpha=0.12, color=blue)
    save(fig, ax, "ratings.png", "Рейтинги соперников", "Рейтинг белых", "Рейтинг чёрных")

