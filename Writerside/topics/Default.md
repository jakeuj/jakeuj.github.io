# Jakeuj 筆記本

<web-summary>Jakeuj 筆記本整理 .NET、ABP、Azure、GCP、Docker、AI 工具、macOS 與開發環境疑難排解，提供可公開查閱的實作筆記與排錯紀錄。</web-summary>

Jakeuj 筆記本整理 .NET、ABP、Azure、GCP、Docker、AI 工具、macOS 與開發環境疑難排解筆記，作為日常實作與問題追蹤的公開知識庫。

[訂閱新文章 RSS](https://jakeuj.com/feed.xml)

<!-- publications:start -->

## 最新文章

- [在 Orca 用 Pi 和 OMP 跑本機 Qwen4，實測 Splash 並行效能](orca-pi-omp-splash-qwen4.md) — 2026-12-21

  用架構圖看懂 Mac 與 Windows 上的 Orca、Pi 和 OMP 如何共用 Splash 的 Qwen4，設定思考強度與 Python、TypeScript 7 的 LSP，並比較 M4 Max 同時處理兩個請求的效能。

- [Microsoft Copilot 與 Copilot Studio 的 Agent 帳號及開通指南](microsoft-copilot-studio.md) — 2026-12-09

  比較 Microsoft Copilot 與 Copilot Studio，查詢 Entra Agent ID、Agent Account、Frontier 授權、Copilot Credits 及管理員開通與排查步驟。

- [用 sshuttle 透過雙網卡 Linux：外網出口與公司內網分流](sshuttle-bypass-restricted-network-via-linux-host.md) — 2026-11-13

  用 sshuttle 經雙網卡 Linux 切換兩種連線方式：在受限網路內使用獨立外網出口，或直接連外網、只把公司內網與 DNS 送進隧道，並驗證路由、服務連線與關閉清理。

- [塔防山賊模擬器存檔修改器：山寨帳房的用法與實作](bandit-save-editor.md) — 2026-10-27

  《塔防山賊模擬器》存檔是 Construct 3 Array 的三維 JSON；山寨帳房在瀏覽器本機讀取 .dat、只替換改到的值並匯出副本，整理使用步驟、修改限制、離線安裝與 macOS ARM64 原生啟動方式。

- [用 GitHub Actions 抓原價屋報價，做成可分享估價單的靜態網站](coolpc-quote-share-github-pages.md) — 2026-10-27

  用 Python 標準函式庫每小時抓原價屋含稅報價、GitHub Actions 只在價格變動時 commit，再以純靜態 GitHub Pages 做可換零件的估價網站；整張估價單壓縮進網址 hash 分享，附 Big5 解碼、品名對照、價格歷史與帶單回原價屋的做法與坑。

- [TOML 繁中翻譯爭議紀實：事件經過與開源 AI 貢獻的教訓](toml-zh-tw-ai-translation-dispute.md) — 2026-10-27

  整理 2026 年 10 月 toml.io 繁體中文翻譯提案因 AI 協助被關閉的事件時間線、各方主張與可查核事實，以及向開源專案送 AI 輔助翻譯 PR 前該注意的慣例、審校證據與溝通方式；附紀實網站的靜態建置與來源差異查核做法。

- [GitHub Projects 草稿不顯示：用 gh 查證與原地轉成 Issue](github-projects-draft-issue-not-visible.md) — 2026-10-23

  GitHub Projects 清單為空但草稿仍能依 ID 讀取時，先排除篩選與封存，再用 gh 原地轉換單張 Draft issue，分別驗證資料、清單與畫面，避免重複新增。

- [AdGuard 不過濾 localhost：User rules 的 $document 例外規則（Mac／Windows）](adguard-localhost-allowlist.md) — 2026-10-22

  在 AdGuard 的 User rules 加入 @@||localhost^$document、@@||127.0.0.1^$document，Windows 再補 @@|http://127.0.0.1:$document，讓本機開發網站在任何 port 都不被封鎖、隱藏元素或改寫 HTML。

- [Azure SQL 稽核寫不進儲存體：金鑰重新產生後要重新儲存稽核設定](azure-sql-auditing-storage-key-rotation.md) — 2026-10-22

  Azure SQL 稽核告警顯示無法寫入儲存體帳戶時，用 Azure CLI 比對稽核驗證方式與儲存體金鑰建立時間找出原因，重新儲存稽核設定並關閉重複的資料庫層稽核。

- [SQL Server OPTION (HASH JOIN)：用途、執行計畫與效能驗證](sql-server-option-hash-join.md) — 2026-10-20

  說明 SQL Server OPTION (HASH JOIN) 的作用範圍、與 INNER HASH JOIN 的差異，並用虛構圖書借閱範例，示範如何從實際執行計畫確認重複掃描、記憶體與查詢耗時。

[查看所有近期文章](recent-posts.md)

## 精選文章

- [DataGrip 連線 Azure SQL：Microsoft Entra Default 驗證 20 秒逾時排錯](datagrip-azure-sql-entra-auth-timeout.md) — 2026-08-17

  DataGrip 使用 Microsoft Entra ID Default 連線 Azure SQL 出現 switchIfEmpty 20 秒逾時時，可從 macOS GUI PATH 與 Azure CLI 自動更新輸出污染快速定位並修復。

- [Apple Silicon Mac 跑本地 LLM 時，MLX、Ollama、LM Studio、oMLX 怎麼選](apple-silicon-mlx-local-llm-tools.md) — 2026-07-01

  Apple Silicon Mac 跑本地 LLM 或 VLM 時，先分清楚 MLX、mlx-lm、mlx-vlm、oMLX、LM Studio、Ollama 與 GGUF 的定位，再依聊天、Hugging Face MLX 模型、coding agent 或跨平台部署選工具。

- [Apple Silicon Mac 用 Docker 跑 SQL Server 2025 避開 AVX crash](sql-server-2025-docker-apple-silicon.md) — 2026-07-01

  Apple Silicon Mac 使用 Docker Desktop 跑 SQL Server 2025 時，如果遇到 AVX assertion crash，優先改用固定 SQL Server 2025 CU tag、開啟 Rosetta amd64 emulation，並避免吃到舊的 2025-latest cache。

## 主題入口

- [.NET／C#](C-Sharp.md)
- [ABP](ABP.md)
- [Azure](Azure.md)
- [Docker](Docker.md)
- [AI／LLM](LLM.md)
- [macOS：開發環境設定](macOS_dotfiles_guide.md)

## 重大更新

- [ABP.IO WEB應用程式框架 授權](ABP.IO-WEB應用程式框架-授權.md) — 2026-12-01

  改用 BookStore 新增圖書的授權案例，從權限定義、角色與服務端檢查說明如何驗證授權。

- [CsvHelper 略過檔頭說明，找到真正的 CSV 標頭](https://jakeuj.com/c-使用-csvhelper-讀取csv並略過前n行非csv內容.html) — 2026-12-01

  以 CsvHelper 33.1 實測辨認欄名、處理引號內逗號，並逐筆讀取資料。

- [IIS Hosting Bundle 安裝後仍無法啟動 ASP.NET Core 怎麼查](DotNetCore-IIS-Hosting-Bundle.md) — 2026-12-01

  從 ANCM、應用程式的目標框架及託管模式區分 IIS 500.19、500.30 與 502.5。

- [IIS 的 FTPS：從 534、530 到登入後無法列目錄](IIS-10-架設-FTP-Over-SSL.md) — 2026-12-01

  區分 FTPS 的 TLS 協商、身分驗證與被動資料連線，逐層排查 IIS 站台。

- [Rider 字型改在哪裡：編輯器、介面與配色方案](JetBrains-Rider-更改字型.md) — 2026-12-01

  分辨 Rider 的編輯器與介面字型，並用同一段中英文測試字重、備援字體及行距。

<!-- publications:end -->

## 關於 Jakeuj {id="about-jakeuj"}

我在這裡分享開發工具、雲端服務與日常實作的技術筆記。較早的文章首發於點部落，整理後的全文與後續更正在 jakeuj.com。

閱讀舊環境的操作時，可以先核對文中記錄的版本。重新跑過的例子會交代測試環境；只能依歷史記錄或官方文件核對的步驟，會在文內說明依據。

- [作品與開源專案](Side-Projects.md)
- [相關連結](links.md)
- [渥吉遊戲股份有限公司(67038125)](https://www.twfile.com/item.aspx?no=67038125#:~:text=10609-,%E8%91%A3%E4%BA%8B%E9%95%B7%20%E6%9C%B1%E7%AB%8B%E6%81%86){ignore-vars="true"}
- 用 [Writerside](https://www.jetbrains.com/writerside/) 取代 [點部落](https://www.dotblogs.com.tw/jakeuj/)
- [抖內](https://www.paypal.com/ncp/payment/PLYGLLUS2Z8VS)
- [贊助](https://paypal.me/jakeuj)
