import argparse
import json
from pathlib import Path

LOG_FILE = Path("study_logs.json")

def save_log(topic: str, minutes: int, log_file: Path = LOG_FILE) -> list[dict]:
    logs = json.loads(log_file.read_text()) if log_file.exists() else []
    logs.append({"topic": topic, "minutes": minutes})
    log_file.write_text(json.dumps(logs, indent=2))
    return logs

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Log your daily study sprint")
    parser.add_argument("--topic", required=True)
    parser.add_argument("--minutes", type=int, required=True)
    args = parser.parse_args()

    all_logs = save_log(args.topic, args.minutes)
    print(f"Saved! Total sessions logged: {len(all_logs)}")