# nvm、nvm-windows 與 fnm 如何選擇與核對版本

<web-summary>依 Windows、WSL 或 macOS 的 shell 選擇管理器，確認專案指定版本與實際執行檔一致。</web-summary>

更新日期：2026-12-01

同一台 Windows 可以有兩套 Node.js 工作環境：原生 PowerShell 一套，WSL 的 Linux shell 另一套。先在實際執行專案的終端機輸入 `node --version`，再決定要在哪一側管理版本。

| 使用環境 | 工具 | 怎麼確認 |
| --- | --- | --- |
| macOS、Linux、WSL 的相容 shell | nvm-sh | 用 `command -v nvm` 確認 shell 函式已載入，再用 `nvm current` 查目前版本 |
| Windows 原生終端機 | nvm-windows | 用 `nvm list` 查已安裝版本，切換後以 `where.exe node` 檢查 Windows 的搜尋路徑 |
| 同時使用多種作業系統 | fnm | 在各自的 shell 初始化後，以 `fnm current` 核對目前版本 |

## 在有版本檔的專案驗證

以 nvm-sh 為例，若存放庫帶有 `.nvmrc`，進入該目錄後執行 `nvm install`、`nvm use`，再比對 `node --version`。開新的終端機後若選到別的版本，先查該 shell 是否載入 nvm，以及團隊有沒有設定進目錄時自動切換。

Windows 原生和 WSL 的安裝位置不同；切一邊的版本後要到同一邊檢查。這次整理依各工具專案的文件，PowerShell 的完整例子放在 [Windows 用 fnm 安裝 Node.js](Node-js.md)。[nvm-sh](https://github.com/nvm-sh/nvm)、[nvm-windows](https://github.com/coreybutler/nvm-windows)、[fnm](https://github.com/Schniz/fnm)
