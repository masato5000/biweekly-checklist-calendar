# -*- coding: utf-8 -*-
"""
アプリケーション設定ファイル
このファイルを編集することで、app.py を変更せずに設定を調整できます
"""

# === UI設定 ===
FONT_SIZE = 7  # メインフォントサイズ
TITLE_FONT_SIZE = 12  # タイトルフォントサイズ
SECTION_FONT_SIZE = 9  # セクションヘッダーフォントサイズ
FONT_FAMILY = "Segoe UI"  # フォント（Windows推奨: "Segoe UI"）

# === チェックリスト設定 ===
THEME1_NAME = "🎯 テーマ1"
THEME1_ITEMS = 16

THEME2_NAME = "🔥 テーマ2"
THEME2_ITEMS = 24

# === 期間設定 ===
PERIOD_DAYS = 14  # 期間の日数
UPDATE_INTERVAL_MINUTES = 1  # 定期更新間隔（分）

# === カラースキーム ===
COLOR_BACKGROUND = "#f0f0f0"  # メイン背景
COLOR_PANEL_BACKGROUND = "white"  # パネル背景
COLOR_DARK_HEADER = "#2c3e50"  # ダークヘッダー
COLOR_SECTION_HEADER = "#34495e"  # セクションヘッダー
COLOR_DAY_HEADER = "#ecf0f1"  # 日付ヘッダー
COLOR_ACHIEVED_BG = "#d5f4e6"  # 達成内容背景
COLOR_ACHIEVED_TEXT = "#27ae60"  # 達成内容テキスト
COLOR_EMPTY_TEXT = "#7f8c8d"  # 未達成テキスト

COLOR_TITLE_FG = "white"  # タイトルテキスト
COLOR_TITLE_SECONDARY = "#ecf0f1"  # タイトル補足テキスト

# === ウィンドウ設定 ===
FULLSCREEN = True  # フルスクリーン起動
WINDOW_TITLE = "2週間チェックリスト & カレンダビュー"

# === ファイル設定 ===
DATA_FILE_NAME = "checklist_data.json"  # データファイル名

# === UI パディング/マージン ===
MAIN_PADX = 5
MAIN_PADY = 5
SECTION_PADX = 5
SECTION_PADY = 5
ITEM_PADX = 10
ITEM_PADY = 2

# === キャレンダ表示設定 ===
CALENDAR_TITLE = "📅 カレンダビュー"
CHECKLIST_TITLE = "チェックリスト"

# === デバッグ設定 ===
DEBUG_MODE = False  # デバッグ出力有効化（True/False）
SHOW_CONSOLE = True  # コンソール出力表示（run.bat 起動時）

# === タイムゾーン ===
TIMEZONE = None  # システムのタイムゾーンを使用（None: 自動検出、'Asia/Tokyo' など）
