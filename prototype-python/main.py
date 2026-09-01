from issue_service import (
    list_issues, 
    register_issue, 
    search_issues, 
    update_issue, 
    delete_issue, 
    show_statistics,
    add_comment_to_issue,
    show_issue_detail
)
from storage import load_issues, save_issues


def show_menu():
    print()
    print("=== 技術課題管理システム ===")
    print("1. 課題一覧")
    print("2. 課題登録")
    print("3. 課題検索")
    print("4. 課題更新")
    print("5. 課題削除")
    print("6. 課題集計")
    print("7. コメント追加")
    print("8. 課題詳細")
    print("0. 終了")


def main():
    issues = load_issues()

    while True:
        show_menu()
        choice = input("メニューを選択してください >> ")

        if choice == "1":
            list_issues(issues)

        elif choice == "2":
            register_issue(issues)
            save_issues(issues)

        elif choice == "3":
            search_issues(issues)

        elif choice == "4":
            update_issue(issues)
            save_issues(issues)

        elif choice == "5":
            delete_issue(issues)
            save_issues(issues)

        elif choice == "6":
            show_statistics(issues)

        elif choice == "7":
            add_comment_to_issue(issues)
            save_issues(issues)

        elif choice == "8":
            show_issue_detail(issues)

        elif choice == "0":
            print("システムを終了します。")
            break

        else:
            print("0～8の数字を入力してください。")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        print("システムを終了します。")

