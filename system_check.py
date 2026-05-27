# -*- coding: utf-8 -*-
"""
システムチェックスクリプト
アプリケーション起動前に環境を検証
"""

import sys
import json
from pathlib import Path

def check_python_version():
    """Python バージョン確認"""
    print("1. Python バージョン確認...")
    version = sys.version_info
    version_str = f"{version.major}.{version.minor}.{version.micro}"
    print(f"   Python {version_str}", end="")
    
    if version.major >= 3 and version.minor >= 6:
        print(" ✓ OK")
        return True
    else:
        print(f" ✗ NG (Python 3.6以上が必要です)")
        return False

def check_tkinter():
    """tkinter モジュール確認"""
    print("2. tkinter モジュール確認...", end=" ")
    try:
        import tkinter
        print("✓ OK")
        return True
    except ImportError:
        print("✗ NG (tkinter がインストールされていません)")
        return False

def check_standard_modules():
    """標準モジュール確認"""
    print("3. 標準ライブラリモジュール確認...", end=" ")
    required_modules = ['json', 'os', 'datetime', 'pathlib']
    
    for module in required_modules:
        try:
            __import__(module)
        except ImportError:
            print(f"✗ NG ({module} が見つかりません)")
            return False
    
    print("✓ OK")
    return True

def check_file_permissions():
    """ファイル権限確認"""
    print("4. ファイル書き込み権限確認...", end=" ")
    
    current_dir = Path(__file__).parent
    test_file = current_dir / ".write_test"
    
    try:
        test_file.write_text("test")
        test_file.unlink()
        print("✓ OK")
        return True
    except PermissionError:
        print("✗ NG (ディレクトリに書き込み権限がありません)")
        return False

def check_app_file():
    """app.py ファイル確認"""
    print("5. app.py ファイル確認...", end=" ")
    
    app_file = Path(__file__).parent / "app.py"
    if app_file.exists():
        print("✓ OK")
        return True
    else:
        print(f"✗ NG (app.py が見つかりません)")
        return False

def check_json_syntax():
    """JSON ファイル確認"""
    print("6. JSON 形式確認...", end=" ")
    
    test_data = {
        "period_start": "2026-05-27",
        "theme1": {"item_1": {"text": "テスト", "checked": False}},
        "theme2": {},
        "calendar_entries": {}
    }
    
    try:
        json_str = json.dumps(test_data, ensure_ascii=False)
        json.loads(json_str)
        print("✓ OK")
        return True
    except:
        print("✗ NG (JSON形式エラー)")
        return False

def check_data_file():
    """データファイル確認"""
    print("7. 既存データファイル確認...", end=" ")
    
    data_file = Path(__file__).parent / "checklist_data.json"
    if data_file.exists():
        try:
            with open(data_file, 'r', encoding='utf-8') as f:
                json.load(f)
            print("✓ OK (有効なデータ)")
            return True
        except:
            print("⚠ 警告 (データファイルが破損しています)")
            return False
    else:
        print("✓ OK (新規作成します)")
        return True

def main():
    print("=" * 60)
    print("2週間チェックリスト & カレンダビュー")
    print("システムチェック")
    print("=" * 60)
    print()
    
    checks = [
        check_python_version(),
        check_tkinter(),
        check_standard_modules(),
        check_file_permissions(),
        check_app_file(),
        check_json_syntax(),
        check_data_file()
    ]
    
    print()
    print("=" * 60)
    
    passed = sum(checks)
    total = len(checks)
    
    print(f"チェック結果: {passed}/{total} 合格")
    
    if passed == total:
        print("✓ 環境チェック完了！アプリケーションの起動準備が完了しました。")
        print()
        print("実行方法:")
        print("  1. launch.vbs をダブルクリック")
        print("  2. または run.bat をダブルクリック")
        return 0
    else:
        print("✗ 環境チェックで問題が見つかりました。")
        print("   上記の NG 項目を解決してください。")
        return 1
    
    print("=" * 60)

if __name__ == "__main__":
    exit_code = main()
    print()
    input("Enterキーを押して終了...")
    sys.exit(exit_code)
