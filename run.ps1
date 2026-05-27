# -*- coding: utf-8 -*-
# 2週間チェックリスト & カレンダビュー アプリケーション起動スクリプト（PowerShell版）

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

# Pythonが利用可能か確認
$pythonCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $pythonCmd) {
    Write-Host "エラー: Pythonがインストールされていません。" -ForegroundColor Red
    Read-Host "Enterキーを押して終了"
    exit 1
}

# アプリケーション実行
python app.py

if ($LASTEXITCODE -ne 0) {
    Write-Host "エラーが発生しました。" -ForegroundColor Red
    Read-Host "Enterキーを押して終了"
}
