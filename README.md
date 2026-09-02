# Technical Issue Manager

## Overview

A system for centrally managing technical issues that arise during customer support and project development.

This prototype helps users track issue details, priorities, statuses, assignees, due dates, progress, and comment history, reducing missed tasks and making project progress easier to monitor.

## 概要

顧客対応やプロジェクト業務で発生する技術課題を一元管理するシステムです。

課題の内容、優先度、対応状況、担当者、期限、進捗、コメント履歴などを登録・検索・更新・削除・集計することで、対応漏れを防ぎ、進捗状況を確認しやすくします。

## Development Plan

- September 4, 2026: Python command-line prototype
- October 9, 2026: Java / Servlet / MySQL / Spring Boot web application

## Python Prototype Features

- List issues
- Create an issue
- Search issues
- Update an issue
- Delete an issue
- Display issue statistics
- Add comments to issues
- Reply to comments
- Display issue details
- Show comment count and updated time in the issue list
- Save data in JSON format

## Current Prototype

This prototype is implemented as a Python command-line application.

Data is stored in JSON format and can be loaded again after restarting the program.

The current prototype also supports issue comments, reply-to-comment history, and issue detail viewing.

## Usage

Run the prototype from the `prototype-python` folder.

```bash
python main.py
```

## Menu

```text
=== 技術課題管理システム ===
1. 課題一覧
2. 課題登録
3. 課題検索
4. 課題更新
5. 課題削除
6. 課題集計
7. コメント追加
8. 課題詳細
0. 終了
```

## Folder Structure

```text
technical-issue-manager/
├── README.md
├── docs/
└── prototype-python/
    ├── main.py
    ├── issue_service.py
    ├── storage.py
    └── data/
        └── issues.json
```

## Future Expansion

The current prototype will be used as the foundation for a future Java / Servlet / MySQL / Spring Boot web application.

## License

No license has been specified yet.
