# Windows 用 fnm 安裝 Node.js，並確認 PowerShell 用到哪一版

<web-summary>從 fnm 初始化、專案版本檔到 node.exe 實際路徑，逐步排查換終端機後找不到 Node.js 的原因。</web-summary>

更新日期：2026-12-01

舊筆記固定安裝 Node.js 18。重建舊專案時，先查看專案的 `.node-version`、`.nvmrc` 或 `package.json` 的 `engines`。新專案可從 [Node.js 發行狀態表](https://nodejs.org/en/about/previous-releases) 選擇仍在支援中的 LTS。

## PowerShell 的 fnm 設定

1. 依 [fnm 安裝說明](https://github.com/Schniz/fnm) 在 Windows 安裝 fnm，例如 `winget install Schniz.fnm`。重新開啟 PowerShell，用 `Get-Command fnm` 確認目前工作階段找得到它。
2. 執行 `fnm env --use-on-cd --shell powershell | Out-String | Invoke-Expression` 初始化這個 shell。若希望每次開啟都生效，把這一行放進該 PowerShell 的個人設定檔一次。
3. 在已有版本檔的專案目錄執行 `fnm use --install-if-missing`。沒有版本檔時明確指定專案所需的主版本，再執行下列檢查。

```powershell
fnm current
node --version
npm --version
Get-Command node -All
```

若版本不一致，從 `Get-Command` 排在第一的執行檔判斷是否選到了另一套 Node.js。手動把某個版本的安裝目錄永久放在 PATH 前方，之後切換版本也可能繼續用到它。

本次在 macOS 確認可分別讀出 Node.js v26.13.1 和 npm 11.20.0；Windows 的安裝與 shell 初始化依 fnm 文件整理。使用其他管理器可看 [nvm、nvm-windows 與 fnm](NVM.md)。
