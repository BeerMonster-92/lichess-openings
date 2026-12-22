import numpy as np


def numpy_results(games):
    turns = np.array([g["turns"] for g in games])
    above_average = turns[turns > turns.mean()]
    table = np.array([[g["white"], g["black"]] for g in games])
    return [
        f"Размер массива полуходов: {turns.shape}",
        f"Среднее: {turns.mean():.2f}, максимум: {turns.max()}",
        f"Партий длиннее среднего: {len(above_average)}",
        f"Рейтинги белых и чёрных: {table.shape}",
        str(table[:3, :2])
    ]
