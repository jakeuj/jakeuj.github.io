# 最新文章

<web-summary>依發布日期瀏覽 Jakeuj 的近期技術文章，涵蓋雲端、開發工具與實作排錯筆記。</web-summary>

這裡收錄已整理發布日期的文章，尚未涵蓋全部歷史文章；其他筆記可從左側分類瀏覽。

[訂閱新文章 RSS](https://jakeuj.com/feed.xml) · [返回首頁](Default.md)

## 2026 {#year-2026-1}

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

## 2026（續 1） {#year-2026-2}

- [線上課程背景播放 JavaScript：套用、還原與計時驗證](elearning-progress-api-visibility.md) — 2026-10-19

  保留可直接複製的線上課程背景播放 JavaScript，暫時停用 CourseReader 的頁面可見性處理與定期回應確認，附執行條件、還原指令，以及 API 回存和伺服器時數認列的驗證限制。

- [Wi-Fi 7 路由器單房間升級：1G 光世代該買哪一台](wifi-7-router-single-room-upgrade.md) — 2026-10-16

  單房間搭配 1G 光世代，升級 Wi-Fi 7 優先看 6GHz 與裝置能力；比較台灣三頻路由器價格、Wi-Fi 8 草案產品與等待價值，整理 Quest 3 無線 PC VR、頻段分配及 RT-AX82U 的 AiMesh 接線。

- [領取 Claude Max 與 Team 方案每月免費 API 額度](claude-max-team-monthly-api-credits.md) — 2026-10-13

  說明 Claude Max 5x、Max 20x 與 Team 方案每月附贈的 Claude Platform API 額度金額、資格、如何把 claude.ai 帳號連結到 Console 組織完成領取，以及自動儲值與額度不累積等注意事項。

- [Azure CLI az login 訂閱選擇器：觸發條件、關閉方式與快速登入](azure-cli-login-subscription-selector.md) — 2026-10-12

  Azure CLI az login 出現 Announcements 與訂閱選擇器時，依互動登入、TTY 與 core.login_experience_v2 判斷觸發條件，並用 --subscription、--skip-subscription-discovery 或關閉設定讓登入更快、腳本不卡住。

- [C# 狀態機、狀態模式與策略模式：差異與選擇](csharp-state-machine-state-pattern.md) — 2026-10-07

  以同一套 C# 訂單規則比較 switch、轉移表與 State Pattern，說明狀態機和策略模式的差異，並依行為複雜度、轉移規則及共存效果選擇設計。

- [Evennia 中文指令解析與 CmdSet 實作](evennia-chinese-commands-cmdsets.md) — 2026-10-07

  在 Evennia 6.1 實作繁體中文玩家指令，用 arg_regex 決定空格與緊密式輸入，並以 CmdSet 的 priority、Union 與持久化設定處理指令覆寫及暫時互動。

- [Evennia 時間與狀態更新機制怎麼選](evennia-time-state-updates.md) — 2026-10-07

  在 Evennia 6.1 依玩法選擇時間戳、delay、Script、TickerHandler 或 OnDemandHandler，用冷卻、延後通知、天氣與植物生長範例說明持久化、停止訂閱和伺服器停機時間的差異。

- [用 graphify 把 repo 做成知識圖，發布到 GitHub Pages](graphify-knowledge-graph-github-pages.md) — 2026-10-07

  用 graphify 把 repo 的程式、文件與截圖整理成可互動的知識圖，補上 viewport、noindex 與返回連結後發布到 GitHub Pages；附建圖 token 成本實測、增量更新做法，以及 AST 與 LLM 節點 ID 對不上的修法。

- [Unity IL2CPP iOS IPA 研究筆記：從 Mach-O、runtime resolver 到 pre-sign hook](ios-unity-il2cpp-ipa-research-notes.md) — 2026-10-07

  在 Apple Silicon Mac 研究 Unity IL2CPP iOS IPA 時，從 Mach-O、cryptid 與 runtime IL2CPP API 建立版本鎖定 registry，辨識既有 relay patch，並用 Mac-first A/B 測試與 pre-sign hook 釐清 iOS code signing 問題。

- [Unity 回合制戰鬥核心設計：狀態機、技能、Buff 與單例](unity-turn-based-battle-core.md) — 2026-10-07

  Unity 手遊同時只有一場玩家戰鬥時，單例可以合理代表目前戰鬥；透過狀態機安排時序、技能公式重用運算、Buff 集合保存效果，並以獨立情境測試保護已運作的規則。

## 2026（續 2） {#year-2026-3}

- [聖火降魔錄 萬縷千絲（萬紫千紅）培養計算器：成長率公式與坐騎加成](fire-emblem-fortunes-weave-growth-calculator.md) — 2026-10-06

  《聖火降魔錄 萬縷千絲》（萬紫千紅）的角色成長是個人、職業與坐騎成長率逐級擲骰，職業補正只在當下職業生效；從遊戲內目前的等級、職業與實際能力值出發預測轉職路線，並整理凱伊篇坐騎與戰車兵的成長加成規則。

- [FramePack Windows 一鍵包支援 RTX 5090：升級 PyTorch cu128 與 SageAttention](framepack-rtx-5090-windows.md) — 2026-10-06

  FramePack Windows 一鍵包內建 torch 2.6.0+cu126，在 RTX 5090 等 Blackwell（sm_120）顯卡會出現 no kernel image 錯誤；用一鍵包內建 Python 升級到 torch 2.10.0+cu128，再加裝 triton-windows 與 SageAttention 即可正常生成並加速。

- [Gradio 在 Windows 反覆出現 WinError 10022 的原因與修正](gradio-asyncio-winerror-10022.md) — 2026-10-06

  在 Windows 用 Python 3.10 執行 Gradio（例如 FramePack）時，console 反覆出現 _call_connection_lost 的 OSError WinError 10022；這是 asyncio Proactor 在連線已斷開後呼叫 shutdown 失敗，可以用 sitecustomize.py 只包住這個呼叫來修正。

- [ROG Astral LC RTX 5090 冷排風扇不亮、不轉：磁吸接頭暫時恢復後復發](rog-astral-lc-rtx5090-fan-connector.md) — 2026-10-06

  ROG Astral LC RTX 5090 冷排風扇壓回磁吸接頭後僅暫時恢復，過一陣子又停止；負載截圖顯示 Fan 2 為 88% 卻是 0 RPM。此個案已復發，需檢查接頭固定、線組與風扇模組。

- [Ghostty 搭配 Herdr：macOS 滑鼠點擊、選字與安裝設定](ghostty-herdr-mouse-reporting-macos.md) — 2026-09-17

  在 macOS 使用 Ghostty 執行 Herdr 時，保留 mouse reporting 即可點擊 pane、tab、Space 與 Agent，並用 Shift 拖曳切換成終端機原生選字。

- [用 GitHub Actions 自動發布 Chrome 與 Edge 擴充套件到商店](chrome-edge-extension-cd-github-actions.md) — 2026-09-14

  瀏覽器擴充套件打 tag 後由 GitHub Actions 打包 zip、建 GitHub Release，並用 Edge Add-ons Publish API v1.1 與 Chrome Web Store API v2 自動上傳送審；本文整理憑證申請、workflow 寫法與常見坑。

- [DataGrip 連線 Azure SQL：Microsoft Entra Default 驗證 20 秒逾時排錯](datagrip-azure-sql-entra-auth-timeout.md) — 2026-08-17

  DataGrip 使用 Microsoft Entra ID Default 連線 Azure SQL 出現 switchIfEmpty 20 秒逾時時，可從 macOS GUI PATH 與 Azure CLI 自動更新輸出污染快速定位並修復。

- [Azure App Service Private Endpoint：Web、API、Auth 的 Split-horizon DNS](azure-app-service-split-horizon-dns.md) — 2026-08-07

  Azure App Service Web、API、Auth 以 Private Endpoint 與 Private DNS Zone 實作 Split-horizon DNS，讓外部經 WAF、內部沿用相同 FQDN 走私網。

- [使用 ipatool 下載、解壓與驗證 App Store IPA](app-store-ipa-ipatool-download-extract.md) — 2026-08-05

  在 macOS 使用 ipatool 從 App Store 下載官方加密 IPA，透過 unzip 指定解壓路徑，並檢查版本、簽章 metadata 與 Mach-O cryptid。

- [在 macOS CrossOver 的 Guild Wars 2 啟用 arcdps](crossover-guild-wars-2-arcdps.md) — 2026-07-15

  在 macOS 使用 CrossOver 執行 Guild Wars 2 時，除了把 arcdps 的 d3d11.dll 放到遊戲目錄，還要在 Wine 設定加入 Native then Builtin DLL override 才能正常載入。

## 2026（續 3） {#year-2026-4}

- [oMLX Ornith-1.0-35B-8bit 給 Codex 使用的設定紀錄](omlx-ornith-codex-settings.md) — 2026-07-08

  整理在 MacBook Pro M4 Max 128 GB 上用 oMLX 執行 Ornith-1.0-35B-8bit 給 Codex 使用時，context window、thinking、reasoning parser、Responses API、model catalog 與 CC Switch 遠端壓縮的已知問題與建議設定。

- [Codex Plugin 建立指南](codex-plugin-build-guide.md) — 2026-07-02

  從零開始建立一個 Codex plugin：了解 repo 結構、plugin.json、agents/openai.yaml、skills、MCP、apps、hooks 與 marketplace 的完整工作流程。

- [在 oMLX 設定 Claude Code Desktop 與 CLI 使用本地模型](omlx-claude-code-desktop-setup.md) — 2026-07-02

  說明如何在 oMLX 設定 claude-\* 模型別名，讓 Claude Code Desktop 與 Claude Code CLI 直接連線到本地 macOS Apple Silicon 上運行的 Claude 系列模型，包含 API 連線設定、環境變數與 cc-switch 模型切換工具。

- [Apple Silicon Mac 跑本地 LLM 時，MLX、Ollama、LM Studio、oMLX 怎麼選](apple-silicon-mlx-local-llm-tools.md) — 2026-07-01

  Apple Silicon Mac 跑本地 LLM 或 VLM 時，先分清楚 MLX、mlx-lm、mlx-vlm、oMLX、LM Studio、Ollama 與 GGUF 的定位，再依聊天、Hugging Face MLX 模型、coding agent 或跨平台部署選工具。

- [Codex App 搭配 oMLX 伺服器運行 Qwen3.6 35B 設定筆記](codex-app-omlx-qwen3-6-setup.md) — 2026-07-01

  說明如何在本機利用 oMLX 伺服器提供 Qwen3.6 35B 模型給 Codex App 使用，包含 sampling 設定、認證機制與模型目錄的對應關係。

- [35B 級距 Coding Agent 模型比較：Ornith-1.0、Qwen3.6、Gemma 4](ornith-qwen-gemma-35b-model-comparison.md) — 2026-07-01

  比較 Ornith-1.0-35B、Qwen3.6-35B 與 Gemma 4 31B 在 coding agent benchmark 與企業內部 MIS 場景的選型差異。

- [Apple Silicon Mac 用 Docker 跑 SQL Server 2025 避開 AVX crash](sql-server-2025-docker-apple-silicon.md) — 2026-07-01

  Apple Silicon Mac 使用 Docker Desktop 跑 SQL Server 2025 時，如果遇到 AVX assertion crash，優先改用固定 SQL Server 2025 CU tag、開啟 Rosetta amd64 emulation，並避免吃到舊的 2025-latest cache。

- [GGUF、半精度、模型蒸餾與 Q4_K_M 筆記](gguf_fp16_distill_q4km_notes.md) — 2026-06-12

  理解 GGUF、FP16/BF16、Distill 與 Q4_K_M 的差異，判斷本地 LLM 下載時該選半精度、蒸餾模型或量化格式。

- [llama.cpp、Ollama、LM Studio、vLLM](llm_local_serving_comparison_notes_zh-TW.md) — 2026-06-12

  比較 llama.cpp、Ollama、LM Studio 與 vLLM 的定位、模型格式、部署場景與企業內部 LLM serving 選型建議。

- [Ollama DiffusionGemma](ollama_diffusiongemma_notes_2026-06-12.md) — 2026-06-12

  判斷 DiffusionGemma 目前是否適合用 Ollama 執行，並比較 vLLM、llama.cpp DiffusionGemma 分支與 GGUF CLI 的可行路線。

## 2026（續 4） {#year-2026-5}

- [bizhub C651i Mac 印表機驅動安裝說明](bizhub-c651i-macos-driver-install.md) — 2026-06-11

  在 macOS 安裝 KONICA MINOLTA bizhub C651i 印表機驅動，並用固定 IP、IPP 佇列與 C651i PS driver 重新加入印表機。

- [ABP 分離 Auth/API 專案部署到 Azure 與 Akamai 檢查表](abp-azure-akamai-deployment-checklist.md) — 2026-06-10

  ABP 分離式 Auth/API 專案部署到 Azure App Service 並經 Akamai 對外服務時，用這份檢查表對齊 hostname、TLS/SNI、OpenIddict redirect URI、SelfUrl 與前端 OIDC 設定。

- [Akamai Forward Host Header 對 App Service redirect 與 cookie 的影響](akamai-origin-host-header-app-service.md) — 2026-06-10

  釐清 Akamai Forward Host Header 如何影響 App Service 登入轉址、cookie 與公開網域設定。

- [macOS SSH 連線遇到 hostname 無法解析時，用 mDNS 或 hosts 處理](macos-mdns-ssh-hostname-resolution.md) — 2026-05-29

  排查 macOS SSH 主機名稱無法解析問題，依情境使用 mDNS 的 .local 名稱或 hosts 固定別名。

- [Azure App Service VNet Integration 連 Azure SQL Managed Instance Private Endpoint 的 DNS 筆記](azure-app-service-sql-mi-private-dns.md) — 2026-04-30

  設定 App Service 連線 Azure SQL Managed Instance Private Endpoint 所需的私人 DNS，並驗證名稱解析。

- [Azure App Service VNet Integration 後如何查內網 IP](azure-app-service-vnet-private-ip.md) — 2026-04-30

  使用 WEBSITE_PRIVATE_IP 查詢 App Service VNet Integration 的出站內網 IP，分辨與 Private Endpoint 入站位址的差異。

- [Evennia 開發 MUD 遊戲起手筆記](evennia-mud-development.md) — 2026-04-20

  用 Python 3.14 與 uv 建立 Evennia 6.1 遊戲專案，完成初始化、資料庫 migration 與第一個繁體中文指令，並理解 game dir、CmdSets、Typeclasses 與持久化資料的分工。

## 2023 {#year-2023-1}

- [Git 的 .gitignore 與 .git/info/exclude 怎麼選](https://jakeuj.com/git-gitignore-和-gitinfoexclude-的區別.html) — 2023-12-25

  用 .gitignore 共用規則、用 .git/info/exclude 保留本機規則，並以 git check-ignore 和 git ls-files 找出檔案仍被追蹤的原因。

- [Git stash 與 Rider Shelf：怎麼保存未提交修改](https://jakeuj.com/git-stash-和-shelve-的區別.html) — 2023-12-25

  實測 stash 的未追蹤檔、指定路徑與 apply，說明 Rider Shelf 的補丁適用場合。

- [Ubuntu 用 systemd 啟動 Python 虛擬環境中的服務](如何在-ubuntu-設定開機自動執行-python-服務.md) — 2023-10-04

  將 venv、工作目錄與執行帳號寫進 systemd unit，並用 journalctl 區分路徑、權限與程式錯誤。

- [MiniExcel 用樣板產生 Excel：1.x 與 2.0 寫法、串流回傳與常見錯誤](https://jakeuj.com/c-net-excel-miniexcel.html) — 2023-06-13

  MiniExcel 用 Excel 樣板產生檔案：1.x 的 SaveAsByTemplate、2.0 的 FillTemplate、API 直接回傳串流、合計公式，以及升級 2.0 的編譯錯誤與 ValueTuple 例外的實測結果。

- [PowerShell 自簽憑證：區分 Azure P2S 的根憑證與用戶端憑證](PowerShell-Self-Signed-Certificate.md) — 2023-06-09

  說明 P2S 上傳的 CER、用戶端安裝的 PFX，以及簽發關係、私鑰和信任範圍的核對方式。

- [Windows 11 檔案總管變慢：先找出是哪個資料夾](Windows-檔案總管緩慢甚至沒有回應.md) — 2023-04-11

  分別檢查首頁、下載資料夾與網路位置，保留能判斷問題來源的比較結果。

## 2022 {#year-2022-1}

- [Windows 11 透過 SFTP 連到自己的 WSL](SFTP-to-WSL-on-Windows-11.md) — 2022-06-01

  先驗證 WSL 裡的 SSH 服務，再分辨 localhost、WSL2 NAT 與鏡像網路的連線範圍。

- [SQL Server 服務無法啟動 Error 1069：帳號密碼與 LocalDB 的判斷](MSSQL-Local-Db-服務無法啟動-Error-1069.md) — 2022-03-14

  Error 1069 是 Windows 服務無法用設定的帳號登入。依服務帳號判斷密碼要留空或更新，用事件 7038、7041 找原因；LocalDB 不是 Windows 服務，改用 sqllocaldb 排查。

- [CsvHelper 略過檔頭說明，找到真正的 CSV 標頭](https://jakeuj.com/c-使用-csvhelper-讀取csv並略過前n行非csv內容.html) — 2022-03-11

  以 CsvHelper 33.1 實測辨認欄名、處理引號內逗號，並逐筆讀取資料。

## 2021 {#year-2021-1}

- [LINQ 多欄位 Join：複合鍵與 Left Join](LINQ-Join-with-Multiple-Conditions-in-On-Clause.md) — 2021-09-01

  用跨店重複編號的資料，實測 LINQ 查詢語法、方法語法，以及 .NET 10 的 LeftJoin。

- [ABP.IO WEB應用程式框架 授權](ABP.IO-WEB應用程式框架-授權.md) — 2021-07-26

  用書店的新增圖書功能連起 ABP 的權限定義、角色授權和應用服務檢查，再用兩種身分驗證 API。

- [IIS Hosting Bundle 安裝後仍無法啟動 ASP.NET Core 怎麼查](DotNetCore-IIS-Hosting-Bundle.md) — 2021-05-10

  從 ANCM、應用程式的目標框架及託管模式區分 IIS 500.19、500.30 與 502.5。

- [Windows Update 0x8024401C：從更新來源查逾時原因](Windows-Update-Error-Code-0x8024401c.md) — 2021-03-17

  Windows Update 回報 0x8024401C 時，先辨認裝置向 WSUS 或 Microsoft 掃描更新，再分別檢查 DNS、連接埠、Proxy 和更新記錄。

- [Windows Terminal 的透明背景與 PowerShell 提示字元](開始使用透明背景-Powerline-in-Windows-Terminal-吧.md) — 2021-02-01

  分開設定 Terminal 的透明度、Nerd Font 與 Oh My Posh，逐層排查方框字和提示字元。

## 2019 {#year-2019-1}

- [ASP.NET Core 的 HSTS 與 HTTPS 重新導向](HSTS-And-HTTPS-Redirection-In-ASP-NET-Core.md) — 2019-12-18

  分清楚 ASP.NET Core 的 UseHttpsRedirection 和 UseHsts，並用 curl 驗證轉址、HSTS 標頭與反向代理設定。

- [IIS 的 FTPS：從 534、530 到登入後無法列目錄](IIS-10-架設-FTP-Over-SSL.md) — 2019-06-27

  區分 FTPS 的 TLS 協商、身分驗證與被動資料連線，逐層排查 IIS 站台。

- [Rider 字型改在哪裡：編輯器、介面與配色方案](JetBrains-Rider-更改字型.md) — 2019-06-14

  分辨 Rider 的編輯器與介面字型，並用同一段中英文測試字重、備援字體及行距。

- [思源字體怎麼選：繁體中文字形、等寬字與網頁備援](https://jakeuj.com/字型介紹-noto-思源字體-sans-serif-無襯線-serif-襯線體-mono-等寬.html) — 2019-04-10

  用一行中英混排區分 Sans、Serif、Mono 與 TC 字形，並說明桌面 TTC 與網頁 WOFF2 的選擇。

- [.NET HttpClient 的連線重用、DNS 更新與重試](小心.NET-HttpClient.md) — 2019-01-25

  在 .NET 10 用 IHttpClientFactory 或 PooledConnectionLifetime 管理 HttpClient，驗證 TCP 連線重用，並避免重試時重複送出寫入請求。

## 2018 {#year-2018-1}

- [在 Rider 建立 EF Core migration 並更新資料庫](Migration-database-update-in-Rider.md) — 2018-12-25

  用 SQLite 實測 dotnet ef 的新增、產生 SQL 與更新流程，對照 Rider 的目標專案及啟動專案。
