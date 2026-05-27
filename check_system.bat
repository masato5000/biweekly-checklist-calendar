@echo off
REM -*- coding: utf-8 -*-
REM システムチェック実行スクリプト

cd /d "%~dp0"

REM Pythonが存在するか確認
where python >nul 2>nul
if errorlevel 1 (
    echo エラー: Pythonがインストールされていません。
    echo Windows 10/11 の Microsoft Store から Python をインストールしてください。
    pause
    exit /b 1
)

REM システムチェック実行
python system_check.py

if errorlevel 1 (
    pause
    exit /b 1
)
