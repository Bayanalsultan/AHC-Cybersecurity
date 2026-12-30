# Failed Login Detector

Counts failed logins per IP address in a **synthetic** log and flags addresses with 5 or more failures.

| File | Description |
|---|---|
| `detect_failures.py` | Main script |
| `generate_data.py` | Creates the sample data |
| `data/login_attempts.csv` | 100 login attempts |
| `data/alerts.csv` | Flagged IP addresses |

```bash
pip install -r requirements.txt
python generate_data.py
python detect_failures.py
```

**Result:** 100 attempts, 41 failures, 3 flagged IPs.
