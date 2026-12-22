from collections import defaultdict


def group_by(games, field):
    groups = defaultdict(list)
    for game in games:
        groups[game[field]].append(game)
    return groups


def percent(games, color):
    wins = sum(game["winner"] == color for game in games)
    return 100 * wins / len(games)


def rating_group(game):
    difference = game["white"] - game["black"]
    if difference > 100:
        return "Белые сильнее"
    if difference < -100:
        return "Чёрные сильнее"
    return "Разница до 100"
