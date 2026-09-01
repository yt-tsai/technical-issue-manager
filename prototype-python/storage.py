import json
from pathlib import Path


DATA_FILE = Path(__file__).parent / "data" / "issues.json"


def load_issues():
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            issues = json.load(file)

        for issue in issues:
            if "comments" not in issue:
                issue["comments"] = []
            if "updated_at" not in issue:
                issue["updated_at"] = issue.get("created_at", "")
                
        return issues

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
