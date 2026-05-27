# -*- coding: utf-8 -*-
"""
Windows ショートカット作成ユーティリティ
デスクトップやスタートメニューにアプリケーション起動用ショートカットを作成します
"""

import os
import sys
from pathlib import Path

def create_desktop_shortcut():
    """デスクトップにショートカットを作成"""
    try:
        import win32com.client
        
        desktop = Path.home() / "Desktop"
        shortcut_path = desktop / "2週間チェックリスト.lnk"
        
        app_path = Path(__file__).parent / "app.py"
        
        shell = win32com.client.Dispatch("WScript.Shell")
        shortcut = shell.CreateShortCut(str(shortcut_path))
        shortcut.TargetPath = sys.executable
        shortcut.Arguments = str(app_path)
        shortcut.WorkingDirectory = str(Path(__file__).parent)
        shortcut.IconLocation = sys.executable
        shortcut.save()
        
        print(f"✓ ショートカットを作成しました: {shortcut_path}")
        return True
    except ImportError:
        print("エラー: pywin32 がインストールされていません")
        print("以下のコマンドで対応できます:")
        print("  pip install pywin32")
        return False
    except Exception as e:
        print(f"エラー: ショートカット作成に失敗しました: {e}")
        return False


def create_vbs_launcher():
    """VBScriptベースの起動スクリプトを作成"""
    vbs_content = f'''Dim objShell
Set objShell = CreateObject("WScript.Shell")

' 現在のディレクトリを取得
Dim fso, currentDir
Set fso = CreateObject("Scripting.FileSystemObject")
currentDir = fso.GetParentFolderName(WScript.ScriptFullName)

' Pythonアプリケーションを非表示で実行
objShell.Run "python """ + '"' + """app.py""" + '"' + """", 1, False
'''
    
    vbs_path = Path(__file__).parent / "launch.vbs"
    with open(vbs_path, 'w', encoding='utf-8') as f:
        f.write(vbs_content)
    
    print(f"✓ VBS起動スクリプトを作成しました: {vbs_path}")
    return True


if __name__ == "__main__":
    print("=" * 50)
    print("2週間チェックリスト - 起動ユーティリティ")
    print("=" * 50)
    
    print("\n1. VBScriptベースの起動スクリプト (launch.vbs) を作成中...")
    create_vbs_launcher()
    
    print("\n2. デスクトップショートカットの作成を試みます...")
    if not create_desktop_shortcut():
        print("\n代替方法:")
        print("- run.bat をダブルクリックしてアプリケーションを起動")
        print("- または launch.vbs をダブルクリック")
    
    print("\n" + "=" * 50)
    print("完了しました！")
    print("=" * 50)
