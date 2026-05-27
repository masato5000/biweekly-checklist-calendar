Dim objShell, objFSO, currentDir, pythonExe, appPath

Set objShell = CreateObject("WScript.Shell")
Set objFSO = CreateObject("Scripting.FileSystemObject")

REM 現在のディレクトリを取得
currentDir = objFSO.GetParentFolderName(WScript.ScriptFullName)

REM Pythonw の場所を確認
Dim objExec, pythonwPath
Set objExec = objShell.Exec("cmd /c where pythonw 2>nul")
pythonwPath = ""
Do While Not objExec.StdOut.AtEndOfStream
    line = Trim(objExec.StdOut.ReadLine())
    If Len(line) > 0 Then
        pythonwPath = line
        Exit Do
    End If
Loop

REM app.py のフルパスを構築
appPath = currentDir & "\app.py"

REM アプリケーションを実行（非表示）
On Error Resume Next
If pythonwPath <> "" Then
    command = chr(34) & pythonwPath & chr(34) & " " & chr(34) & appPath & chr(34)
    objShell.Run command, 0, False
Else
    command = "python " & chr(34) & appPath & chr(34)
    objShell.Run command, 1, False
End If
If Err.Number <> 0 Then
    Err.Clear
    command = "python " & chr(34) & appPath & chr(34)
    objShell.Run command, 1, False
End If
On Error Goto 0
