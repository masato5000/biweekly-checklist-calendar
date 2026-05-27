@echo off
REM -*- coding: utf-8 -*-
REM 2週間チェックリスト & カレンダビュー アプリケーション起動スクリプト

cd /d "%~dp0"

REM Pythonが存在するか確認
where python >nul 2>nul
if errorlevel 1 (
    echo エラー: Pythonがインストールされていません。
    pause
    exit /b 1
)

REM アプリケーション起動（コンソールを表示しない）
set "PYTHONW="
for /f "delims=" %%P in ('where pythonw 2^>nul') do set "PYTHONW=%%P"
if defined PYTHONW (
    start "" "%PYTHONW%" "%~dp0app.py"
) else (
    where python >nul 2>nul
    if errorlevel 1 (
        echo エラー: Python が見つかりません。
        pause
        exit /b 1
    )
    start "" python "%~dp0app.py"
)

exit /b 0
