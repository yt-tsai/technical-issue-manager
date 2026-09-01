from datetime import datetime

# [Tool] 課題IDを検索
def find_issue_by_id(issues, issue_id):
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
    return None

# [Tool] 進捗バーで表示
def create_progress_bar(progress):
    total_blocks = 10
    filled_blocks = progress * total_blocks // 100
    empty_blocks = total_blocks - filled_blocks

    return "█" * filled_blocks + "░" * empty_blocks

# --- 課題登録 ---
def register_issue(issues):
    print()
    print("--- 課題登録 ---")

    # 登録するため、存在しているidを+1にして、next_idに宣言する。
    next_id = max([issue["id"] for issue in issues], default=0) + 1

    title = input("件名 >> ").strip()
    customer = input("顧客名 >> ").strip()
    product = input("製品・プロジェクト >> ").strip()
    priority = input("優先度 (High / Medium / Low) >> ").strip().title()

    # 進捗率を入力する
    while True:
        try:
            progress = int(input("進捗率（0〜100） >> "))

            if 0 <= progress <= 100:
                break

            print("0〜100の整数を入力してください。")

        except ValueError:
            print("0〜100の整数を入力してください。")

    # Status状況 (Open / In Progress / Resolved)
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
        "comments": [],
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    issues.append(issue)


    print()
    print(f"課題ID {next_id} を登録しました。")

# --- 課題一覧 ---
def list_issues(issues):
    print()
    print("--- ↓課題一覧↓ ---")

    if not issues:
        print("登録されている課題はありません。")
        return

    for issue in issues:
        progress_bar = create_progress_bar(issue["progress"])
        comment_count = len(issue.get("comments", []))

        print()
        print(f'【 ID：{issue["id"]} 】')
        print(
            f'件名： {issue["title"]} | '
            f'顧客： {issue["customer"]} | '
        )
        print(
            f'製品・プロジェクト： {issue["product"]} | '
        )
        print(
            f'担当者： {issue["assignee"]} | '
            f'状況： {issue["status"]}'
        )
        print(
            f'優先度： {issue["priority"]} | '
            f'期限： {issue["due_date"]}'
        )
        print(
            f'課題内容： {issue["description"]}'
        )
        print(
            f'コメント数： {comment_count} | '
            f'更新日時： {issue.get("updated_at", issue.get("created_at", ""))}'
            )
        print(
            f'進捗率： [{progress_bar}] '
            f'{issue["progress"]}%'
        )

    print()
    print("--- ↑課題一覧↑ ---")
    print()

# --- 課題検索 ---
def search_issues(issues):
    print()
    print("--- 課題検索 ---")

    if not issues:
        print("登録されている課題はありません。")
        return

    # 検索キーワードを入力
    keyword = input("検索キーワード >> ").strip().lower()

    if keyword == "":
        print("検索キーワードを入力してください。")
        return

    results = []

    # 検索用の文字列を作成
    for issue in issues:
        target_text = (
            issue["title"] + " " +
            issue["customer"] + " " +
            issue["product"] + " " +
            issue["priority"] + " " +
            issue["status"] + " " +
            issue["assignee"] + " " +
            issue["due_date"] + " " +
            issue["description"]
        ).lower()

        if keyword in target_text:
            results.append(issue)

    if not results:
        print("該当する課題はありません。")
        return

    print(f"該当件数： {len(results)} 件")
    list_issues(results)

# --- 課題更新 ---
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

    # issuesの中に対応するIDのissueをissueに入れる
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

# --- 課題削除 ---
def delete_issue(issues):
    print()
    print("--- 課題削除 ---")

    if not issues:
        print("登録されている課題はありません。")
        return

    try:
        issue_id = int(input("削除するID >> "))
    except ValueError:
        print("正しいIDを入力してください。")
        return

    # issuesの中に対応するIDのissueをissueに入れる
    issue = find_issue_by_id(issues, issue_id)

    if issue is None:
        print("指定された課題が見つかりません。")
        return

    print(f"削除対象：ID {issue['id']} / 件名 {issue['title']}")

    confirm = input("本当に削除しますか？ (y/n) >> ").strip().lower()
    if confirm != "y":
        print("削除を中止しました。")
        return

    issues.remove(issue)
    print("課題を削除しました。")

# --- 課題集計 ---
def show_statistics(issues):
    print()
    print("--- 課題集計 ---")

    if not issues:
        print("登録されている課題はありません。")
        return

    total = len(issues)
    open_count = sum(1 for issue in issues if issue["status"] == "Open")
    in_progress_count = sum(1 for issue in issues if issue["status"] == "In Progress")
    resolved_count = sum(1 for issue in issues if issue["status"] == "Resolved")

    high_count = sum(1 for issue in issues if issue["priority"] == "High")
    medium_count = sum(1 for issue in issues if issue["priority"] == "Medium")
    low_count = sum(1 for issue in issues if issue["priority"] == "Low")

    print(f"総件数： {total}")
    print(f"Open： {open_count}")
    print(f"In Progress： {in_progress_count}")
    print(f"Resolved： {resolved_count}")
    print(f"High： {high_count}")
    print(f"Medium： {medium_count}")
    print(f"Low： {low_count}")

# --- 課題コメント追加 ---
def add_comment_to_issue(issues):
    print()
    print("--- 課題コメント追加 ---")

    if not issues:
        print("登録されている課題はありません。")
        return

    try:
        issue_id = int(input("コメントを追加する課題ID >> "))
    except ValueError:
        print("正しいIDを入力してください。")
        return

    issue = find_issue_by_id(issues, issue_id)

    if issue is None:
        print("指定された課題が見つかりません。")
        return

    print(f"対象課題：ID {issue['id']} / 件名 {issue['title']}")

    if issue["comments"]:
        print()
        print("既存コメント一覧：")
        for comment in issue["comments"]:
            reply_text = f" -> reply to #{comment['reply_to']}" if comment.get("reply_to") else ""

            print(f"#{comment['comment_id']} {comment['author']}: {comment['content']} {reply_text}")

    author = input("投稿者名 >> ").strip()
    to_user = input(f"To [{issue['assignee']}] >> ").strip()
    if to_user == "":
        to_user = issue["assignee"]

    cc_input = input("CC (カンマ区切りで複数可) >> ").strip()
    if cc_input == "":
        cc_list = []
    else:
        cc_list = [name.strip() for name in cc_input.split(",") if name.strip() != ""]

    reply_input = input("返信するコメント番号 (Enterで新規コメント) >> ").strip()

    if reply_input == "":
        reply_to = None
    else:
        try:
            reply_to = int(reply_input)
        except ValueError:
            print("正しい番号を入力してください。")
            return

        if not any(comment["comment_id"] == reply_to for comment in issue["comments"]):
            print("指定されたコメント番号が見つかりません。")
            return

    content = input("コメント内容 >> ").strip()

    if content == "":
        print("コメント内容を入力してください。")
        return

    next_comment_id = max((comment.get("comment_id", 0) for comment in issue["comments"]), default=0) + 1

    comment = {
        "comment_id": next_comment_id,
        "reply_to": reply_to,
        "author": author,
        "to": to_user,
        "cc": cc_list,
        "content": content,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    issue["comments"].append(comment)
    issue["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("コメントを追加しました。")


def show_issue_detail(issues):
    print()
    print("--- 課題詳細 ---")

    if not issues:
        print("登録されている課題はありません。")
        return

    try:
        issue_id = int(input("詳細を表示する課題ID >> "))
    except ValueError:
        print("正しいIDを入力してください。")
        return

    issue = find_issue_by_id(issues, issue_id)

    if issue is None:
        print("指定された課題が見つかりません。")
        return

    print()
    print(f"ID： {issue['id']}")
    print(f"件名： {issue['title']}")
    print(f"顧客名： {issue['customer']}")
    print(f"製品・プロジェクト： {issue['product']}")
    print(f"優先度： {issue['priority']}")
    print(f"状況： {issue['status']}")
    print(f"進捗率： {issue['progress']}%")
    print(f"担当者： {issue['assignee']}")
    print(f"期限： {issue['due_date']}")
    print(f"課題内容： {issue['description']}")
    print(f"作成日時： {issue['created_at']}")
    print(f"更新日時： {issue['updated_at']}")

    print()
    print("--- コメント履歴 ---")

    if not issue["comments"]:
        print("コメントはまだありません。")
        return

    for i, comment in enumerate(issue["comments"], start=1):
        print()
        print(f"#{comment.get('comment_id', i)}")

        if comment.get("reply_to") is not None:
            print(f"返信元： #{comment['reply_to']}")

        print(f"投稿者： {comment['author']}")
        print(f"To： {comment['to']}")
        print(f"CC： {', '.join(comment['cc']) if comment['cc'] else 'なし'}")
        print(f"内容： {comment['content']}")
        print(f"日時： {comment['created_at']}")
