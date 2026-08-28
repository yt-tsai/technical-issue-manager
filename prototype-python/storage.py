import json
from pathlib import Path


DATA_FILE = Path(__file__).parent / "data" / "issues.json"


def load_issues():
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("データファイルの形式が正しくありません。")
        return []


def save_issues(issues):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            issues,
            file,
            ensure_ascii=False,
            indent=2,
        )
