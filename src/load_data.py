import csv
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_data():
    games = []
    with open(ROOT / "data/source.csv", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            date = datetime.fromtimestamp(float(row["created_at"]) / 1000, timezone.utc)
            games.append({
                "id": row["id"],
                "month": date.strftime("%Y-%m"),
                "opening": row["opening_name"].split(":")[0].strip(),
                "white": int(row["white_rating"]),
                "black": int(row["black_rating"]),
                "winner": row["winner"],
                "turns": int(row["turns"])
            })
    return games
