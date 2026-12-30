import csv
from datetime import datetime
from statistics import median


def hours_to_reply(row):
    created = datetime.fromisoformat(row["created_at"])
    replied = datetime.fromisoformat(row["first_reply_at"])
    return (replied - created).total_seconds() / 3600


def summarise(path):
    with open(path, newline="") as f:
        hours = [hours_to_reply(row) for row in csv.DictReader(f)]
    within_24h = sum(h <= 24 for h in hours) / len(hours) * 100
    return median(hours), within_24h


if __name__ == "__main__":
    med, pct = summarise("tickets_sample.csv")
    print(f"Median first reply: {med:.1f} h")
    print(f"Replies within 24h: {pct:.0f}%")
