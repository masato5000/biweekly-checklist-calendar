# 2週間チェックリスト & カレンダービュー

![GitHub repo size](https://img.shields.io/github/repo-size/masato5000/biweekly-checklist-calendar?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)

> GitHub公開用リポジトリ: `masato5000/biweekly-checklist-calendar`

2週間ごとの周期を自動管理し、テーマ別のチェックリストとリアルタイムカレンダービューで進捗を可視化するWindows向けPythonアプリです。

## 概要

このプロジェクトは、企業向けポートフォリオや配布用アプリとしても使えるように設計されています。以下の点で実運用に適した構成を備えています。

- **フルスクリーン表示に対応**
- **2週間ごとの自動リセット**
- **テーマ別チェックリスト**（テーマ1: 16項目、テーマ2: 24項目）
- **リアルタイムに更新されるカレンダービュー**
- **GitHub ActionsによるCI**

## 主な機能

### チェックリスト
- テーマ1: 16項目
- テーマ2: 24項目
- 各項目は自由に入力・編集可能
- チェックで完了を記録し、カレンダービューに反映

### 2週間期間管理
- 現在の2週間期間を自動で算出
- 14日経過後は次の期間に自動更新
- 更新時にチェックリストとカレンダービューがリセット

### カレンダービュー
- 2週間分の日付を列挙
- チェックした項目を該当日に表示
- 未達成日は「（未達成）」と表示

## GitHub公開・配布向け構成

- `README.md`：プロジェクト説明と使い方
- `.gitignore`：不要ファイルの除外設定
- `LICENSE`：MITライセンス
- `requirements.txt`：外部依存なし（tkinterは標準ライブラリ）
- `.github/workflows/python-app.yml`：CI構成
- `pyproject.toml`：パッケージ情報

## インストールと起動

### 要件
- Windows 10 / 11
- Python 3.6 以上
- tkinter（Python標準ライブラリとして付属）

### 起動方法

1. `app.pyw` をダブルクリック
   - コンソールを表示せずに起動可能
2. `launch.vbs` をダブルクリック
3. `run.bat` をダブルクリック
4. コマンドプロンプト / PowerShell
   ```bash
   python app.py
   ```

### 初回起動後
- `checklist_data.json` が自動生成されます
- このファイルは個人データなので `.gitignore` に追加しています

## 使い方

1. 左側のチェックリストに項目を入力
2. 完了した項目をチェック
3. 右側のカレンダービューに達成内容が反映
4. 2週間経過で自動リセット

## 企業ポートフォリオとして

このリポジトリは、以下の要素を備えています。

- 実用性のあるUI/UX
- Windows向けPython GUIアプリ
- GitHub ActionsによるCI設計
- 明確なドキュメント
- MITライセンスで配布可能

## カスタマイズ

- `config.py` でフォントや色を調整可能
- `app.py` の `self.font_size = 7` で表示サイズを変更
- `theme1` / `theme2` の項目数も `app.py` で変更可能

## ライセンス

このソフトウェアは [MIT License](LICENSE) の下で公開されています。
