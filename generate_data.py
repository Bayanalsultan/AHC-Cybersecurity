import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd

random.seed(42)
START = datetime(2026, 12, 1, 8, 0, 0)

PLAN = {
    "192.0.2.10": (3, 12),
    "192.0.2.25": (1, 8),
    "198.51.100.7": (2, 5),
    "198.51.100.14": (4, 4),
}
for n in range(1, 13):
    PLAN[f"203.0.113.{n}"] = (5 if n <= 1 else 4, [0, 1, 1, 2][n % 4])

outcomes = []
for ip, (ok, failed) in PLAN.items():
    outcomes += [(ip, "success")] * ok + [(ip, "failure")] * failed
random.shuffle(outcomes)

time = START
rows = []
for ip, outcome in outcomes:
    time += timedelta(seconds=random.randint(10, 300))
    rows.append({"timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                 "ip_address": ip, "outcome": outcome})

Path("data").mkdir(exist_ok=True)
pd.DataFrame(rows).to_csv("data/login_attempts.csv", index=False)
print(f"Created data/login_attempts.csv with {len(rows)} rows")
