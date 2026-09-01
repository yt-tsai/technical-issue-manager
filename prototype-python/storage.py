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

                for idx, comment in enumerate(issue["comments"], start=1):
                    if "comment_id" not in comment:
                        comment["comment_id"] = idx
                    if "reply_to" not in comment:
                        comment["reply_to"] = None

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
