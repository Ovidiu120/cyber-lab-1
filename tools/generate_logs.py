import csv
from datetime import datetime, timedelta, timezone
import argparse

def generate(count=600):
    start = datetime(2026, 1, 1, 10, tzinfo=timezone.utc)
    for i in range(count):
        burst = 100 <= i < 110
        yield {"timestamp": (start + timedelta(seconds=i*6)).isoformat(), "src_ip": "192.0.2.99" if burst else f"192.0.2.{1+i%20}", "user": "target" if burst else f"user{i%20}", "action": "failure" if burst or i%7==0 else "success"}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output")
    parser.add_argument("--count", type=int, default=600)
    args = parser.parse_args()
    with open(args.output, "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["timestamp","src_ip","user","action"])
        writer.writeheader()
        writer.writerows(generate(args.count))
