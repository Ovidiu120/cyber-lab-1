import csv
from collections import Counter
from datetime import datetime
from pathlib import Path

def detect(rows, threshold=5):
    counts = Counter()
    for row in rows:
        if row["action"] != "failure":
            continue
        ts = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
        bucket = ts.replace(minute=ts.minute // 5 * 5, second=0, microsecond=0)
        counts[(bucket.isoformat(), row["src_ip"], row["user"])] += 1
    return {key: count for key, count in counts.items() if count >= threshold}

if __name__ == "__main__":
    with (Path(__file__).resolve().parents[1] / "datasets/authentication.csv").open() as handle:
        for key, count in sorted(detect(csv.DictReader(handle)).items()):
            print(*key, count)
