import json
from datetime import datetime, timezone
from pathlib import Path

ACCOUNT = "mhrz_.26"
DATA_FILE = Path("bot_status.json")

def main():
    status = {
        "bot": "PR SOCIAL AUTO BOT",
        "account": ACCOUNT,
        "status": "active",
        "mode": "monitoring",
        "last_check": datetime.now(timezone.utc).isoformat(),
        "completed_tasks": 0,
        "rewards": 0
    }

    DATA_FILE.write_text(
        json.dumps(status, indent=2),
        encoding="utf-8"
    )

    print(json.dumps(status, indent=2))

if __name__ == "__main__":
    main()
