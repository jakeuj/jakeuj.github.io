# Microsoft Copilot 與 Copilot Studio 的 Agent 帳號及開通指南

<web-summary>比較 Microsoft Copilot 與 Copilot Studio，查詢 Entra Agent ID、Agent Account、Frontier 授權、Copilot Credits 及管理員開通與排查步驟。</web-summary>

只需要用 AI 協助查資料、摘要郵件或整理文件時，先看現有的 Copilot 工作版授權。需要自己定義 Agent 的知識來源、工具和工作流程時，用 Copilot Studio。若 Agent 還要有自己的信箱、出現在公司目錄，並用該身分參與 Microsoft 365 工作流程，再評估 **Agent Account**。 [Copilot 授權比較](https://learn.microsoft.com/en-us/copilot/plan/copilot-overview) · [Copilot Studio 概覽](https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio) · [Agent Account](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account)

**資料查證日期**　2026 年 12 月 9 日。以下依 Microsoft 公開文件整理。預覽入口、授權及執行結果由管理員在目標租戶驗證。

## Microsoft Copilot、Copilot Studio 與 Agent 365 {#copilot-products}

| 產品或體驗 | 用途 |
| --- | --- |
| Microsoft Copilot 個人版 | 一般問答、網頁查詢與個人工作。 [個人與商務版說明](https://support.microsoft.com/en-us/microsoft-365-copilot/what-s-the-difference-between-microsoft-copilot-free-and-copilot-in-microsoft-365) |
| Microsoft Copilot Chat 工作版 | 使用公司或學校帳號登入。符合資格的訂閱提供有企業資料保護的聊天，基本體驗以網頁資料為主。透過 Agent 使用部分組織資料的情境可能按量計費。 [Copilot Chat 概覽](https://learn.microsoft.com/en-us/copilot/overview) · [Agent 授權與用量](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/cost-considerations) |
| Microsoft 365 Copilot 加購授權 | 依使用者既有權限使用郵件、會議和文件等工作資料，並在 Word、Excel、Outlook 或 Teams 等應用程式使用對應功能。 [Microsoft Copilot 授權比較](https://learn.microsoft.com/en-us/copilot/plan/copilot-overview#compare-microsoft-365-copilot-licenses) |
| Microsoft Copilot Studio | 低程式碼開發平台，用來建立、測試與發佈 Agent、工作流程及應用程式。Teams、Microsoft Copilot 和網站等通路的支援範圍依 harness 和功能而異。 [Copilot Studio 概覽](https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio) |
| Microsoft Agent 365 | 供管理員盤點、監控、治理與保護組織的 Agent。符合資格的 Microsoft 365 訂閱可加購，Microsoft 365 E7 也包含此服務。 [Agent 365 服務說明](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365) |

### 在 Copilot Studio 選擇 harness {#choose-harness}

| Harness | 適用情境 | 發布狀態 |
| --- | --- | --- |
| Standard harness | 以 Topics 設計可預期的對話，例如 IT FAQ、知識查詢或服務單分流。 | 正式推出 |
| Microsoft Copilot harness | 多步驟推理、文件處理和多工具協調，例如從不同資料來源彙整進度再產生報告。 | 正式推出，個別功能仍有各自的推出狀態 |
| Customer Conversation harness | 客服語音與聊天，由主 Agent 協調專門的子 Agent，必要時轉接真人。 | 預覽，實際接入客服中心的方式依發佈平台而異 |

[三種 harness 的用途](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-overview) · [Copilot Studio 更新紀錄](https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new)

知識來源提供回答時可參考的內容，例如 SharePoint 文件。工具則用來查詢或執行操作，可依 harness 使用 Connector、REST API、MCP 伺服器或其他 Agent。流程適合處理有固定步驟的工作，例如驗證欄位、建立服務單及通知審核者。上線前應核對所選 harness 的工具、觸發和通路支援，並用後端的授權規則限制可執行的操作。 [Copilot Studio 概覽](https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio) · [Microsoft Copilot harness 功能比較](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview)

## Entra Agent ID 和 Agent Account {#agent-identities}

**Microsoft Entra Agent ID** 是 Copilot Studio 用於驗證 Agent 的 Microsoft Entra 服務主體。Standard harness 建立 Agent 時即佈建。Microsoft Copilot harness 在首次發佈時佈建，即使尚未設定通路也一樣。管理員可在 Entra 查登入紀錄及管理身分，並針對受支援的 Connector 權限套用條件式存取。既有 Agent 可能沿用舊的 App Registration。 [身分佈建與驗證](https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview) · [Entra Agent ID 管理](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities)

**Agent Account** 讓 Microsoft Copilot harness 的 Agent 在 Microsoft 365 擁有專用的 Entra 帳號、信箱和目錄項目。租戶成員可在支援的情境透過郵件、Teams 或 Office 留言與它互動。具備帳號的 Agent 也會有獨立管理的 Entra Agent ID。這是雲端 Agent 專用帳號，工具仍各自使用設定的驗證身分，權限須按工作所需授予。 [Agent Account 的能力與權限](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account)

**遷移既有 Agent。** 若要提早將 App Registration 遷移為 Entra Agent ID，手動遷移目前為預覽。Global Administrator、Power Platform Administrator 或 Dynamics 365 Administrator 可在開啟 Power Platform inventory 後，從 Power Platform admin center 的 `Actions → Recommendations → Active` 找到遷移建議。先遷移測試 Agent，驗證登入、既有通路、工具與流程後，再分批處理。官方文件有提供還原步驟。 [Entra Agent ID 遷移](https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-migrate-api-entra-agent-identity)

## 開通 Agent Account {#enable-agent-account}

1. **Global Administrator 登記 Agent 365 Frontier。** 在 [Microsoft 365 admin center](https://admin.microsoft.com/) 開啟 `Agents → Overview → Try now`，接受 Microsoft Agent 365 條款，並依下節核對租戶授權及計費條件。
2. **租戶管理員啟用 Copilot Studio 範本。** 在 `All Agents` 以 `Agent template: Yes` 篩選，選擇 `Copilot Studio (Frontier) → Activate`。在 `Users` 步驟勾選可建立 Agent 帳號的使用者或群組。
3. **Power Platform 管理員選擇 Early 測試環境。** 在 [Power Platform admin center](https://admin.powerplatform.microsoft.com/) 確認環境清單的 `Release cycle` 為 `Early`。可在支援的區域建立新的 sandbox，建立時選 `Get new features early`。要把既有環境移到 Early 時，官方流程是複製到新建的 Early 環境。
4. **在指定環境開啟 Agent accounts。** 在 Power Platform admin center 的 `Copilot → Settings → Agent accounts` 選擇該環境並開啟設定。
5. **建立者新增帳號並發佈。** 開啟 [Copilot Studio Preview](https://copilotstudio.preview.microsoft.com/)，切到同一個 Early 環境，建立 Microsoft Copilot harness Agent。依目前指南在新 Agent 儲存前，從名稱下方選 `Agent account → Add account`，設定名稱和可編輯的郵件別名，並在首次發佈前完成新增。發佈成功後才會啟用帳號並佈建目錄、信箱等資源。Teams 是否出現也受租戶的 Teams 授權影響。

[Agent Account 開通與發佈](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account) · [Early release cycle 環境](https://learn.microsoft.com/en-us/power-platform/admin/early-release)

### 授權與 Copilot Credits {#agent-licensing}

截至查證日，Microsoft 的建立指南與服務說明分別描述了以下條件。選用哪套取決於目標租戶實際取得的預覽方式。

| 官方文件 | 租戶與建立者條件 | 帳號與計費 |
| --- | --- | --- |
| Copilot Studio Agent Account 建立指南 | 租戶加入 Frontier 並接受 Agent 365 條款。建立者須具備 Microsoft 365 E5 加上 Agent 365，或 Microsoft 365 E7。Agent 365 Frontier 的註冊文件另列租戶至少有一個 E7 的條件。 | 發佈時從租戶指派一份 `Microsoft 365 Frontier for AI Teammates` 給 Agent，並另計用量。 [建立指南](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account#prerequisites) · [Agent 365 Frontier 資格](https://learn.microsoft.com/en-us/microsoft-agent-365/frontier) |
| Microsoft 365 Resources for Agents 服務說明 | Copilot Studio 自 2026 年 12 月 7 日起針對 Frontier 客戶推出 Public Preview。此服務說明列出租戶須有至少一個 Microsoft 365 Copilot 或 E7 授權，並對 Copilot Studio 建立者啟用用量計費。 | 帳號、電子郵件和持續可用的 Microsoft 365 資源每個 Agent 每月 **100 Copilot Credits**。郵件收發、模型、工具、執行等另按用量計費。 [服務說明與計費](https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents) |

Agent 365 Frontier 的 FAQ 說明，進入 Public Preview 的 Agent 範本會改用 Microsoft 365 Resources for Agents。Copilot Studio 的建立指南仍以 Frontier 授權池描述發佈條件。因此，採購前先在 Microsoft 365 admin center 核對 `Agents → Overview` 及 `Billing → Licenses`，再確認測試環境的 Copilot Credits 和支出政策。Agent 365 正式版採使用者授權，美國產品頁的公開標價為每位使用者每月 15 美元、按年付費，與上述每個 Agent 的資源費分開計算。 [Agent 365 Frontier FAQ](https://learn.microsoft.com/en-us/microsoft-agent-365/frontier) · [Agent 365 定價](https://www.microsoft.com/en-us/microsoft-agent-365) · [管理 Copilot Studio 支出](https://learn.microsoft.com/en-us/microsoft-365/copilot/usage-based-billing-manage-copilot-studio-costs)

估算測試成本時也要看 harness。Microsoft Copilot harness 的建置、測試及執行皆可能消耗 Copilot Credits。Standard harness 在 Microsoft 365 通路由已授權的使用者以自身身分互動時，部分符合條件的用量可由使用者授權涵蓋。自動觸發的流程和其他通路應另查計費表。 [Copilot Credits 計費概覽](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-credit-overview) · [依情境管理 Copilot Studio 用量](https://learn.microsoft.com/en-us/power-platform/admin/manage-usage-microsoft-copilot-harness)

### 帳號啟用後的協作限制 {#agent-account-limits}

- 對象必須在同一租戶。郵件對話最多 250 人，且仍須通過存取驗證。Teams 與 Office 留言僅支援官方列出的情境。 [Agent Account 限制](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account#current-limitations)
- 支援產生新文件。定點修改、共同編輯既有文件、讀取受保護的文件，以及部分 Graph 操作和權限範圍仍有限制。 [受保護文件與支援範圍](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account#protected-documents)
- 帳號使用共用記憶，即使一對一對話也是如此。對話中記住的資訊可能用於與其他使用者互動，預覽期間無法選擇退出。試用時使用合成或已核准可供測試群組共享的資料。 [Agent Account 共用記憶 FAQ](https://learn.microsoft.com/en-us/microsoft-copilot-studio/faq-agent-accounts)

## 管理員檢查表 {#admin-checklist}

先確認目標環境及 Agent 的 harness。以下的 `Security`、`Manage` 和 `Copilot` 路徑位於 Power Platform admin center。若環境加入環境群組，確認設定是否由群組規則繼承。

| 項目與狀態 | 管理層級與設定位置 | 驗證方式 |
| --- | --- | --- |
| Agent 驗證控制，預覽 | 環境或環境群組。`Security → Identity and access → Authentication for agents`。 | 檢查建立者可選的驗證方式，並重測已發佈的 Agent。政策不符時，既有 Agent 可能停止回應。 [驗證控制](https://learn.microsoft.com/en-us/power-platform/admin/security/configure-authentication-controls-for-agents) |
| 發佈通路控制，預覽 | 環境或環境群組。`Security → Identity and access → Agent access channels`。 | 檢查 `Channels` 的政策提示。通路須同時通過此設定和資料原則，至少要設定一個允許的通路才能發佈。 [通路控制](https://learn.microsoft.com/en-us/power-platform/admin/security/configure-channel-connected-agent-publishing#configure-agent-channel-access-in-the-power-platform-admin-center) |
| Connected Agents 控制，預覽 | 環境。`Copilot → Settings → Connected Agents Copilot Studio`。 | 用同環境中已發佈、允許連線且已適當分享的 Agent 驗證可否加入及呼叫。此設定管理同環境中的 Copilot Studio Agent 連線。 [Connected Agents 設定](https://learn.microsoft.com/en-us/power-platform/admin/security/configure-channel-connected-agent-publishing#configure-connected-agents-for-an-environment) |
| 預覽與實驗模型，依個別模型的狀態 | `Manage → Environments → Settings → Product → Features → Preview and experimental AI models`。環境群組可在 `Rules` 發佈同名規則。 | 重新打開模型清單，確認所需模型符合地區、harness 和模型供應商政策。 [環境與群組規則](https://learn.microsoft.com/en-us/power-platform/admin/preview-experimental-ai-models-rule) · [模型可用性](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-model-availability) |

在驗證原則中，`No authentication` 允許建立者選匿名或其他支援方式。`Allow all supported authentication methods` 仍會封鎖匿名。`Require Microsoft authentication` 只開放內建的 Microsoft 驗證，`Require Entra authentication` 也允許手動設定 Entra 驗證。 [管理原則與建立者選項對照](https://learn.microsoft.com/en-us/power-platform/admin/security/configure-authentication-controls-for-agents#how-admin-settings-map-to-user-options-in-copilot-studio)

### Computer Use 和 Cloud PC {#computer-use}

| 功能與狀態 | 管理員條件 | 驗證方式 |
| --- | --- | --- |
| Standard harness 的 Computer Use，正式推出 | 在 `Copilot → Settings → Computer use` 選取環境並允許。依工作負載選擇受支援的執行機器。 | 用具備生成式協調的測試 Agent 驗證一個網頁或 Windows 桌面任務，再確認要發佈的通路有支援。 [Standard harness Computer Use](https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use) |
| Microsoft Copilot harness 的 Computer Use，預覽並分區推出 | 開啟環境的 `Computer use`，再從 `Copilot → Settings → Computer use access control` 選環境及 `Manage website access`。確認支援的模型與允許的網站。 | 建立者在 `Build → Computer use` 啟用，並在 `Preview` 測試允許的公開 HTTPS 網站。此預覽只支援免登入的網站，內網、VPN 和桌面程式都超出支援範圍。 [Microsoft Copilot harness Computer Use](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/computer-use-overview) |
| Standard harness 的 Cloud PC pools，預覽 | 在 `Copilot → Settings → Computer use` 選環境或群組，加入 `Cloud PC` 機器類型。由 IT 管理員確認 Windows 365 for Agents 計費、Entra Join、Intune 和遠端桌面權限。 | 讓測試 Agent 使用已配置的 Cloud PC pool 執行 Windows 工作，並確認機器連線與用量。 [Cloud PC pool 設定](https://learn.microsoft.com/en-us/microsoft-copilot-studio/use-cloud-pc-pool) |

### 遙測、Sales 擴充與自然語言建置 {#telemetry-and-authoring}

| 項目與狀態 | 設定與驗證 |
| --- | --- |
| 環境層級 Application Insights 遙測，預覽 | 在 Managed Environment，由 Power Platform 或 Dynamics 365 管理員備妥 Dataverse 環境管理及 Azure 資源權限，從 `Manage → Data export → App Insights → New data export` 選 `Copilot Studio`。以測試對話在 `dependencies` 驗證所用 harness 的 trace，新設定最久可能等 24 小時。官方也建議用 Early 測試環境評估最新的遙測功能。 [環境層級遙測](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-environment-level-agent-telemetry) · [匯出權限與設定](https://learn.microsoft.com/en-us/power-platform/admin/set-up-export-application-insights) |
| Sales 擴充管理，預覽 | Sales 管理員還需要 Dataverse 的 `Microsoft Copilot administrator` 與 `Environment maker`，或 `System customizer`。在 Copilot Studio 的 CRM 環境進入 `Microsoft 365 Sales → Manage → Enable Plugins`，為適用對象指派 `Microsoft Copilot User`，再用該角色驗證。Microsoft 自家的新版 Sales plugin 已另外宣布正式推出。 [Sales 擴充管理](https://learn.microsoft.com/en-us/microsoft-copilot-studio/manage-sales-m365-copilot) · [Ignite 發布消息](https://www.microsoft.com/en-us/dynamics-365/blog/business-leader/2026/11/17/microsoft-ignite-2026-introducing-dynamics-365-in-copilot/) |
| 自然語言建立自動化方案，可用於生產的預覽 | 官方快速入門描述以自然語言建立 Agent 和 Workflow。先確認 Copilot Studio 環境權限、模型政策和用量計費，再從首頁輸入一個測試需求。該文件未列專用的管理員啟用開關。 [自然語言自動化快速入門](https://learn.microsoft.com/en-us/microsoft-copilot-studio/create-automation-natural-language) |
| Copilot Studio Apps，正式推出 | 含應用程式建立、預覽、發佈與分享，受環境的資料與分享原則約束。用小型測試 App 驗證發佈及目標對象的存取，並確認 Copilot Credits。 [Apps 概覽](https://learn.microsoft.com/en-us/microsoft-copilot-studio/apps-experience/apps-overview) · [更新紀錄](https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new) |

## 用 IT 服務台 Agent 驗證開通 {#it-help-desk-pilot}

在 Early sandbox 建一個服務台 Agent，只讀取測試知識庫和測試工單。讓已核准的同租戶成員寄信查詢一筆測試案件。若流程需要建立工單，先在測試系統加上人工核准，並用 Connector、REST API 或 MCP 本身的權限限制可寫入的範圍。

| 症狀 | 先檢查什麼 |
| --- | --- |
| 建立者看不到 `Agent account` | 確認使用 Copilot Studio Preview、選到 Early 環境、建立者在範本允許的範圍、環境開關已開啟，以及建立者和租戶的預覽資格。 [官方入口排查](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account#create-an-agent-with-an-account) |
| 帳號已設定但發佈失敗 | 核對目標環境的發佈通路與資料原則。若錯誤指向帳號佈建，再按租戶的預覽方式查看 Frontier 授權可用數量，或測試環境的用量計費和支出政策。 [帳號發佈](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account#publish-to-activate-the-account) · [通路控制](https://learn.microsoft.com/en-us/power-platform/admin/security/configure-channel-connected-agent-publishing) |
| 發佈完成，郵件或工具仍無法使用 | 在目錄確認帳號，以同租戶成員寄一封測試郵件並驗證回信。Teams 另查授權與通路政策。若只有工單查詢失敗，先查該工具實際使用的身分和權限，再比對 Entra 登入紀錄或已設定的遙測。 [帳號能力及限制](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account) · [檢查 Agent ID](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities#validate-or-retrieve-agent-identity-details) |

驗收條件是測試成員可找到帳號並收到回信、Agent 能查到允許的測試工單、越權查詢被後端拒絕，寫入流程只在核准後執行。將成功和失敗的測試結果連同租戶採用的授權與計費方式一起記錄，再決定開放對象及部署範圍。
