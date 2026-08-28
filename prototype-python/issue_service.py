from datetime import datetime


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
