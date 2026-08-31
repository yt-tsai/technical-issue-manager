from issue_service import list_issues, register_issue, search_issues, update_issue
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
            print("課題を削除します。")

        elif choice == "6":
            print("課題の集計結果を表示します。")

        elif choice == "0":
            print("システムを終了します。")
            break

        else:
            print("0～6の数字を入力してください。")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        print("システムを終了します。")

