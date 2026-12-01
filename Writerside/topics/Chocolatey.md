# Chocolatey 裝完套件後，終端機為什麼找不到指令？

<web-summary>區分套件登錄、命令搜尋路徑和舊 shell 的環境變數，並核對 Chocolatey 2 的 list 與 search。</web-summary>

更新日期：2026-12-01

在 Windows 安裝命令列工具後，原本開著的 PowerShell 可能還保留舊 PATH。遇到「找不到指令」，可以分別確認套件是否安裝、執行檔在哪裡、以及新開終端機是否得到同樣結果。

## 先查本機，再查套件來源

```powershell
choco --version
choco list --exact git
choco search git --exact
Get-Command git -All
```

在 Chocolatey CLI 2.x，`list` 查詢已安裝的套件，`search` 查詢套件來源。同名套件出現在搜尋結果，不代表本機安裝完成。本例使用不同工具也能照同樣順序排查。[Chocolatey list 說明](https://docs.chocolatey.org/en-us/choco/commands/list/)

## 更新目前 shell 的環境

先關閉並重新開啟終端機，再執行 `Get-Command`。如果新視窗成功，問題範圍就縮小到原工作階段。已載入 Chocolatey PowerShell profile 的環境也可以使用 `refreshenv`；若找不到這個命令，重開終端機即可重新驗證。

若工具有自己的版本管理器，再核對被 PATH 選到的是哪個版本。例子見 [Windows 的 fnm 與 Node.js](Node-js.md)。這次整理依 Chocolatey 文件，未在 Windows 重裝套件。
