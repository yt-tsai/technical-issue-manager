from datetime import datetime


def find_issue_by_id(issues, issue_id):
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
    return None


def update_issue(issues):
    print()
    print("--- 課題更新 ---")

    if not issues:
        print("登録されている課題はありません。")
        return

    # 更新する課題IDを入力
    try:
        issue_id = int(input("更新する課題ID >> "))
    except ValueError:
        print("正しいIDを入力してください。")
        return

    issue = find_issue_by_id(issues, issue_id)

    if issue is None:
        print("指定された課題が見つかりません。")
        return

    print()
    print("更新対応を見つけました！！")
    print("↓")
    print(f"ID： {issue['id']}")
    print(f"件名： {issue['title']}")
    print(f"顧客名： {issue['customer']}")
    print(f"状況： {issue['status']}")

    # 新しい件名を入力
    new_title = input(f"新しい件名 [現在件名：{issue['title']}] >> ").strip()

    if new_title != "":
        issue["title"] = new_title
        issue["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("件名を更新しました。")
    else:
        print("件名は変更しませんでした。")

    # 新しい担当者を入力
    new_assignee = input(f"新しい担当者 [現在担当：{issue['assignee']}] >> ").strip()

    if new_assignee != "":
        issue["assignee"] = new_assignee
        issue["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("担当者を更新しました。")
    else:
        print("担当者は変更しませんでした。")

    # 新しい進捗率を入力
    while True:
        progress_input = input(f"新しい進捗率 [{issue['progress']}] >> ").strip()

        if progress_input == "":
            print("進捗率は変更しませんでした。")
            break

        try:
            new_progress = int(progress_input)

            if 0 <= new_progress <= 100:
                issue["progress"] = new_progress

                if new_progress == 0:
                    issue["status"] = "Open"
                elif new_progress == 100:
                    issue["status"] = "Resolved"
                else:
                    issue["status"] = "In Progress"

                issue["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                print("進捗率を更新しました。")
                break
            else:
                print("0〜100 の整数を入力してください。")
        except ValueError:
            print("0〜100 の整数を入力してください。")

def search_issues(issues):
    print()
    print("--- 課題検索 ---")

    if not issues:
        print("登録されている課題はありません。")
        return

    keyword = input("検索キーワード >> ").strip().lower()

    if keyword == "":
        print("検索キーワードを入力してください。")
        return

    results = []

    for issue in issues:
        target_text = (
            issue["title"] + " " +
            issue["customer"] + " " +
            issue["product"] + " " +
            issue["assignee"] + " " +
            issue["description"]
        ).lower()

        if keyword in target_text:
            results.append(issue)

    if not results:
        print("該当する課題はありません。")
        return

    print(f"該当件数： {len(results)} 件")
    list_issues(results)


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
            f'ID： {issue["id"]} | '
            f'件名： {issue["title"]} | '
            f'優先度： {issue["priority"]} | '
            f'状況： {issue["status"]}'
        )
        print(
            f'顧客： {issue["customer"]} | '
            f'担当者： {issue["assignee"]} | '
            f'期限： {issue["due_date"]}'
        )
        print(
            f"進捗率： [{progress_bar}] "
            f"{issue['progress']}%"
        )
