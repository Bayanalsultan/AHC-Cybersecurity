import pandas as pd

INPUT = "data/login_attempts.csv"
OUTPUT = "data/alerts.csv"
THRESHOLD = 5

df = pd.read_csv(INPUT, parse_dates=["timestamp"])

failures = df[df["outcome"].str.strip().str.lower() == "failure"]

summary = failures.groupby("ip_address")["timestamp"].agg(
    failed_attempts="count", first_failure="min", last_failure="max"
).reset_index()

alerts = summary[summary["failed_attempts"] >= THRESHOLD].sort_values(
    "failed_attempts", ascending=False
).copy()
alerts["alert"] = "FLAGGED"

alerts.to_csv(OUTPUT, index=False)
print(f"Total attempts: {len(df)} | Failures: {len(failures)}")
print(f"IPs with failures: {len(summary)} | Flagged: {len(alerts)}")
print(alerts.to_string(index=False))
