#!/usr/bin/env pythonw
# -*- coding: utf-8 -*-

import subprocess
import sys
from pathlib import Path

if __name__ == '__main__':
    script_dir = Path(__file__).resolve().parent
    app_path = script_dir / 'app.py'
    if not app_path.exists():
        raise FileNotFoundError(f"app.py が見つかりません: {app_path}")

    python_exe = Path(sys.executable)
    if python_exe.name.lower() not in ('pythonw.exe', 'python.exe'):
        python_exe = script_dir / 'pythonw.exe'

    subprocess.Popen([str(python_exe), str(app_path)], close_fds=True)
