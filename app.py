#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import font, messagebox
import json
import os
from datetime import datetime, timedelta
from pathlib import Path

class BiweeklyChecklistApp:
    def __init__(self, root):
        self.root = root
        self.root.title("2週間チェックリスト & カレンダビュー")
        self.root.update_idletasks()
        self.root.state('zoomed')
        self.root.deiconify()
        try:
            self.root.attributes('-zoomed', True)
        except Exception:
            pass
        try:
            self.root.attributes('-fullscreen', False)
        except Exception:
            pass
        self.root.focus_force()
        self.root.after(100, lambda: self.root.focus_force())
        
        # データファイルの設定
        self.base_dir = Path(__file__).resolve().parent
        self.data_file = self.base_dir / "checklist_data.json"
        self.config_file = self.base_dir / "config.json"
        
        # フォントサイズ
        self.font_size = 7
        self.default_font = font.Font(family="Segoe UI", size=self.font_size)
        self.bold_font = font.Font(family="Segoe UI", size=self.font_size, weight="bold")
        
        # データ読み込み
        self.load_data()
        self.check_period_update()
        
        # UI構築
        self.create_ui()
        
        # 定期更新タイマー（1分ごと）
        self.schedule_update()
    
    def load_data(self):
        """データをファイルから読み込む"""
        if self.data_file.exists():
            with open(self.data_file, 'r', encoding='utf-8') as f:
                self.data = json.load(f)
        else:
            self.data = {
                "period_start": datetime.now().strftime("%Y-%m-%d"),
                "theme1": {f"item_{i+1}": {"text": f"テーマ1 項目{i+1}", "checked": False} for i in range(16)},
                "theme2": {f"item_{i+1}": {"text": f"テーマ2 項目{i+1}", "checked": False} for i in range(24)},
                "calendar_entries": {}
            }
            self.save_data()
    
    def save_data(self):
        """データをファイルに保存"""
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
    
    def check_period_update(self):
        """2週間経過したか確認し、必要に応じてリセット"""
        period_start = datetime.strptime(self.data["period_start"], "%Y-%m-%d")
        days_passed = (datetime.now() - period_start).days
        
        if days_passed >= 14:
            # 2週間経過したのでリセット
            self.data["period_start"] = datetime.now().strftime("%Y-%m-%d")
            for theme in ["theme1", "theme2"]:
                for item_key in self.data[theme]:
                    self.data[theme][item_key]["checked"] = False
            self.data["calendar_entries"] = {}  # カレンダビューをリセット
            self.save_data()
    
    def create_ui(self):
        """UI構築"""
        # メインコンテナ
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # タイトルバー
        title_frame = tk.Frame(main_frame, bg="#2c3e50")
        title_frame.pack(fill=tk.X, pady=(0, 5))
        
        title_label = tk.Label(
            title_frame,
            text="📋 2週間チェックリスト & カレンダビュー",
            font=("Segoe UI", 12, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack(pady=5)
        
        period_label = tk.Label(
            title_frame,
            text=self.get_period_text(),
            font=("Segoe UI", 8),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        period_label.pack()
        self.period_label = period_label
        
        # コンテンツ領域
        content_frame = tk.Frame(main_frame, bg="#f0f0f0")
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # 左側：チェックリスト
        left_panel = tk.Frame(content_frame, bg="white", relief=tk.RAISED, bd=1)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 3))
        
        self.create_checklist_panel(left_panel)
        
        # 右側：カレンダビュー
        right_panel = tk.Frame(content_frame, bg="white", relief=tk.RAISED, bd=1)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(3, 0))
        
        self.create_calendar_panel(right_panel)
    
    def create_checklist_panel(self, parent):
        """チェックリストパネルを作成"""
        # スクロール可能な領域
        canvas = tk.Canvas(parent, bg="white", highlightthickness=0)
        scrollbar = tk.Scrollbar(parent, orient=tk.VERTICAL, command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="white")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # マウスホイール対応
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        # テーマ1
        self.create_theme_section(scrollable_frame, "theme1", "🎯 テーマ1", 16)
        
        # テーマ2
        self.create_theme_section(scrollable_frame, "theme2", "🔥 テーマ2", 24)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_theme_section(self, parent, theme_key, theme_name, item_count):
        """テーマセクションを作成"""
        # テーマヘッダー
        header = tk.Frame(parent, bg="#34495e")
        header.pack(fill=tk.X, padx=5, pady=(5, 0))
        
        header_label = tk.Label(
            header,
            text=theme_name,
            font=("Segoe UI", 9, "bold"),
            bg="#34495e",
            fg="white"
        )
        header_label.pack(pady=3)
        
        # チェックリストアイテム
        self.theme_widgets = getattr(self, 'theme_widgets', {})
        self.theme_widgets[theme_key] = {}
        
        for i in range(1, item_count + 1):
            item_key = f"item_{i}"
            item_data = self.data[theme_key].get(item_key, {"text": f"項目{i}", "checked": False})
            
            item_frame = tk.Frame(parent, bg="white")
            item_frame.pack(fill=tk.X, padx=10, pady=2)
            
            # チェックボックス
            var = tk.BooleanVar(value=item_data["checked"])
            checkbox = tk.Checkbutton(
                item_frame,
                variable=var,
                font=self.default_font,
                bg="white",
                command=lambda tk=theme_key, ik=item_key, v=var: self.on_check_change(tk, ik, v)
            )
            checkbox.pack(side=tk.LEFT)
            
            # テキスト入力フィールド
            text_entry = tk.Entry(
                item_frame,
                font=self.default_font,
                width=40,
                border=0,
                bg="#f9f9f9"
            )
            text_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
            text_entry.insert(0, item_data["text"])
            text_entry.bind("<FocusOut>", lambda e, tk=theme_key, ik=item_key, te=text_entry: self.on_text_change(tk, ik, te))
            
            self.theme_widgets[theme_key][item_key] = {
                "checkbox": checkbox,
                "var": var,
                "entry": text_entry
            }
    
    def on_check_change(self, theme_key, item_key, var):
        """チェック状態変更時"""
        is_checked = var.get()
        self.data[theme_key][item_key]["checked"] = is_checked
        
        if is_checked:
            today = datetime.now().strftime("%Y-%m-%d")
            item_text = self.data[theme_key][item_key]["text"]
            if today not in self.data["calendar_entries"]:
                self.data["calendar_entries"][today] = []
            if item_text not in self.data["calendar_entries"][today]:
                self.data["calendar_entries"][today].append(item_text)
        
        self.save_data()
        self.update_calendar()
    
    def on_text_change(self, theme_key, item_key, text_entry):
        """テキスト内容変更時"""
        text = text_entry.get()
        self.data[theme_key][item_key]["text"] = text
        self.save_data()
    
    def create_calendar_panel(self, parent):
        """カレンダビューパネルを作成"""
        # タイトル
        cal_title = tk.Label(
            parent,
            text="📅 カレンダビュー",
            font=("Segoe UI", 10, "bold"),
            bg="white"
        )
        cal_title.pack(pady=5)
        
        # スクロール可能な領域
        canvas = tk.Canvas(parent, bg="white", highlightthickness=0)
        scrollbar = tk.Scrollbar(parent, orient=tk.VERTICAL, command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="white")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        self.calendar_frame = scrollable_frame
        self.update_calendar()
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def update_calendar(self):
        """カレンダビューを更新"""
        # 既存ウィジェットを削除
        for widget in self.calendar_frame.winfo_children():
            widget.destroy()
        
        # 2週間分の期間
        period_start = datetime.strptime(self.data["period_start"], "%Y-%m-%d")
        period_end = period_start + timedelta(days=13)
        
        current = period_start
        while current <= period_end:
            date_str = current.strftime("%Y-%m-%d")
            day_name = current.strftime("%A").replace("Monday", "月").replace("Tuesday", "火").replace("Wednesday", "水").replace("Thursday", "木").replace("Friday", "金").replace("Saturday", "土").replace("Sunday", "日")
            
            # 日付ヘッダー
            day_frame = tk.Frame(self.calendar_frame, bg="#ecf0f1", relief=tk.RAISED, bd=1)
            day_frame.pack(fill=tk.X, padx=5, pady=(5, 2))
            
            day_label = tk.Label(
                day_frame,
                text=f"{current.strftime('%m/%d')} ({day_name})",
                font=("Segoe UI", 8, "bold"),
                bg="#ecf0f1"
            )
            day_label.pack(anchor="w", padx=5, pady=2)
            
            # 達成内容
            entries = self.data["calendar_entries"].get(date_str, [])
            if entries:
                for entry in entries:
                    entry_label = tk.Label(
                        day_frame,
                        text=f"✓ {entry}",
                        font=self.default_font,
                        bg="#d5f4e6",
                        fg="#27ae60",
                        wraplength=250,
                        justify=tk.LEFT
                    )
                    entry_label.pack(anchor="w", padx=15, pady=1)
            else:
                empty_label = tk.Label(
                    day_frame,
                    text="（未達成）",
                    font=self.default_font,
                    bg="#ecf0f1",
                    fg="#7f8c8d"
                )
                empty_label.pack(anchor="w", padx=15, pady=1)
            
            current += timedelta(days=1)
    
    def get_period_text(self):
        """期間テキストを取得"""
        period_start = datetime.strptime(self.data["period_start"], "%Y-%m-%d")
        period_end = period_start + timedelta(days=13)
        days_remaining = 14 - (datetime.now() - period_start).days
        
        return f"期間: {period_start.strftime('%Y年%m月%d日')} ～ {period_end.strftime('%Y年%m月%d日')} (残り{max(0, days_remaining)}日)"
    
    def schedule_update(self):
        """定期的に更新"""
        # 期間確認
        self.check_period_update()
        
        # 2週間経過した場合はUIをリセット
        if (datetime.now() - datetime.strptime(self.data["period_start"], "%Y-%m-%d")).days >= 14:
            self.root.destroy()
            self.__init__(tk.Tk())
            return
        
        # 期間ラベルを更新
        if hasattr(self, 'period_label'):
            self.period_label.config(text=self.get_period_text())
        
        # 次の更新をスケジュール（1分後）
        self.root.after(60000, self.schedule_update)


def main():
    root = tk.Tk()
    app = BiweeklyChecklistApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
