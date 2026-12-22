from arrays import numpy_results
from load_data import ROOT, load_data
from statistics_chess import group_by, percent, rating_group
from plots import draw_charts


def summary(games):
    return f"{len(games)} партий, белые {percent(games, 'white'):.2f}%, чёрные {percent(games, 'black'):.2f}%, ничьи {percent(games, 'draw'):.2f}%"


def main():
    rows = load_data()
    unique = {}
    for game in rows:
        unique.setdefault(game["id"], game)
    games = list(unique.values())
    for game in games:
        game["group"] = rating_group(game)
        average = (game["white"] + game["black"]) / 2
        game["level"] = "До 1600" if average < 1600 else "От 1600"

    openings = group_by(games, "opening")
    popular = {name: group for name, group in openings.items() if len(group) >= 300}
    months = group_by(games, "month")
    gap = sum(abs(g["white"] - g["black"]) for g in games) / len(games)
    lines = [
        f"Строк в CSV: {len(rows)}",
        f"Повторных записей по id: {len(rows) - len(games)}",
        summary(games),
        f"Средняя абсолютная разница рейтингов: {gap:.2f}",
        f"Самый частый дебют: {max(openings, key=lambda k: len(openings[k]))}",
        "Лидеры среди дебютов с 300 партиями и более"
    ]
    for color, label in [("white", "Белые"), ("black", "Чёрные")]:
        best = max(popular, key=lambda k: percent(popular[k], color))
        lines.append(f"{label} — {best}: {summary(popular[best])}")

    for field in ["group", "level"]:
        for name, group in group_by(games, field).items():
            lines.append(f"{name}: {summary(group)}")
    lines.append("\nДебюты по среднему рейтингу пары")
    for name in sorted(popular):
        lines.append(f"{name}: {summary(popular[name])}")
        for level, group in sorted(group_by(popular[name], "level").items()):
            lines.append(f"  {level}: {summary(group)}")
    lines.append("\nМесяцы начала партий (UTC)")
    for month in sorted(months):
        lines.append(f"{month}: {summary(months[month])}")
    lines.extend(numpy_results(games))
    result = "\n".join(lines)
    print(result)
    folder = ROOT / "results"
    folder.mkdir(exist_ok=True)
    (folder / "answers.txt").write_text(result + "\n", encoding="utf-8")
    draw_charts(games, months, popular)


if __name__ == "__main__":
    main()
