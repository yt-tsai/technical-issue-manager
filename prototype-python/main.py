import json
from datetime import datetime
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


def show_menu():
    print()
    print("=== 技術課題管理システム ===")
    print("1. 課題一覧")
    print("2. 課題登録")
    print("3. 課題検索")
    print("4. 課題更新")
    print("5. 課題削除")
    print("6. 課題集計")
    print("0. 終了")


def register_issue(issues):
    print()
    print("--- 課題登録 ---")

    next_id = max([issue["id"] for issue in issues], default=0) + 1

    title = input("件名 >> ").strip()
    customer = input("顧客名 >> ").strip()
    product = input("製品・プロジェクト >> ").strip()
    priority = input("優先度 (High / Medium / Low) >> ").strip().title()

    # Progress
    while True:
        try:
            progress = int(input("進捗率（0〜100） >> "))

            if 0 <= progress <= 100:
                break

            print("0〜100の整数を入力してください。")

        except ValueError:
            print("0〜100の整数を入力してください。")

    # Status
    if progress == 0:
        status = "Open"
    elif progress == 100:
        status = "Resolved"
    else:
        status = "In Progress"

    assignee = input("担当者 >> ").strip()
    due_date = input("対応期限 (YYYY-MM-DD) >> ").strip()
    description = input("課題内容 >> ").strip()

    issue = {
        "id": next_id,
        "title": title,
        "customer": customer,
        "product": product,
        "priority": priority,
        "status": status,
        "progress": progress,
        "assignee": assignee,
        "due_date": due_date,
        "description": description,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    issues.append(issue)
    save_issues(issues)


    print()
    print(f"課題ID {next_id} を登録しました。")


def create_progress_bar(progress):
    total_blocks = 10
    filled_blocks = progress * total_blocks // 100
    empty_blocks = total_blocks - filled_blocks

    return "█" * filled_blocks + "░" * empty_blocks


def list_issues(issues):
    print()
    print("--- 課題一覧 ---")

    if not issues:
        print("登録されている課題はありません。")
        return

    for issue in issues:
        progress_bar = create_progress_bar(issue["progress"])
        print()
        print(
            f'ID: {issue["id"]} | '
            f'件名: {issue["title"]} | '
            f'優先度: {issue["priority"]} | '
            f'状況: {issue["status"]}'
        )
        print(
            f'顧客: {issue["customer"]} | '
            f'担当者: {issue["assignee"]} | '
            f'期限: {issue["due_date"]}'
        )
        print(
            f"進捗率： [{progress_bar}] "
            f"{issue["progress"]}%"
        )


def main():
    issues = load_issues()

    while True:
        show_menu()
        choice = input("メニューを選択してください >> ")

        if choice == "1":
            list_issues(issues)
        elif choice == "2":
            register_issue(issues)
        elif choice == "3":
            print("課題を検索します")
        elif choice == "4":
            print("課題を更新します。")
        elif choice == "5":
            print("課題を削除します。")
        elif choice == "6":
            print("課題の集計結果を表示します。")
        elif choice == "0":
            print("システムを終了します。")
            break
        else:
            print("0～6の数字を入力してください。")


if __name__ == "__main__":
    main()
