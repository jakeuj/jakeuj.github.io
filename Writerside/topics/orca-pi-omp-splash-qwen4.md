# 在 Orca 用 Pi 和 OMP 跑本機 Qwen4，實測 Splash 並行效能

<web-summary>用架構圖看懂 Mac 與 Windows 上的 Orca、Pi 和 OMP 如何共用 Splash 的 Qwen4，設定模型、思考強度與語言伺服器，並比較 M4 Max 同時處理兩個請求的效能。</web-summary>

**代理在哪台電腦執行，語言伺服器就裝在哪台。** Mac 和 Windows 各自用 Orca 啟動 Pi 或 Oh My Pi（OMP），模型推論則集中在 Mac 上，由 Splash 執行 Qwen4。

![Mac 與 Windows 上的代理各自讀寫檔案、執行 Git、測試及 LSP 語言分析，分別經本機 HTTP 和 WireGuard 上的 HTTPS，連到同一台 Mac 上的 Splash，共用兩個 Qwen4 推論名額](orca-pi-omp-splash-architecture.svg){style="block" thumbnail="true" width="700"}

假設在 Windows 問「這個函式有哪些地方在用？」，OMP 會透過語言伺服器協定（LSP）請 Windows 上的語言伺服器查引用，再把結果交給 Mac 上的 Qwen4 解釋。**檔案留在原機，送給模型的上下文仍可能包含路徑、原始碼和工具輸出。**

平常問答、改幾個檔案，我用 Pi。要[跨檔查引用和看診斷](#omp-language-servers)、[用 Hashline 改指定行或分派子代理](#hashline-edit)，我會開 OMP。兩者都能用 Splash。

兩台電腦共用兩個推論名額。假設 Mac 和 Windows 各有一筆請求正在生成，第三筆就得等。我在 M4 Max 上把 Splash 的並行上限從 1 調到 2，`high` 模式下，兩個短請求都完成的時間中位數從 **2.862 秒降到 2.008 秒**。[這組實測](#splash-pair-results)在 Mac 直接呼叫 Splash，沒有計入跨機傳輸和代理執行工具的時間。

## Mac 本機和 Windows 跨機，連線差在哪裡？ {#client-routes}

| 檢查項目 | Mac 本機 | Windows 連到 Mac |
| --- | --- | --- |
| 模型 API 位址 | `localhost` | 自己的 HTTPS 入口，例如 `gateway.example.com` |
| 驗證 | 回環介面免驗證 | 透過 WireGuard 連線，驗證伺服器憑證並送出 Bearer 金鑰 |

**下面的 `localhost` 和 `authHeader: false` 範例只給 Mac 本機使用。** 在 Windows 填 `localhost` 會連回 Windows 自己。我讓 Splash 只監聽 Mac 的回環介面，另外用 HTTPS 入口驗證並轉送請求。Windows 上的 Pi 和 OMP 要分別設定、分別驗證連線。

## 在 Orca 選了模型，為什麼還要改 Pi？ {#orca-launch}

[Orca 的原生聊天介面](https://orca.dev/docs/agents/native-chat)可以直接啟動 Pi 或 OMP。到「設定 → 代理程式（Agents）」展開 Pi，選「聊天」，就能在 Orca 內使用 Pi。

先看 Pi 那一列的完整啟動命令。假設畫面上顯示的是這一行，這次啟動就已經指定模型與思考強度了。

```bash
pi --model splash/qwen4-local --thinking high
```

| 想改的行為 | 要檢查的位置 |
| --- | --- |
| 從 Orca 新開 Pi 對話時固定用哪個模型 | Orca 的 Pi 模型、推理強度與額外參數 |
| 終端機只輸入 `pi` 時用哪個模型 | `~/.pi/agent/settings.json` |
| OMP 主代理和子代理各用哪個模型 | `~/.omp/agent/config.yml` 的 `modelRoles` |
| 用戶端沒指定思考強度時用哪一級 | Splash 的 `--default-reasoning-effort` |

若希望 Orca 跟著 Pi 的預設值走，先清掉 Orca 裡固定的模型與思考參數，確認啟動命令沒有殘留 `--model` 或 `--thinking`。改完開**新對話**驗證，接續舊對話可能恢復原本的模型。

## 先確認 Splash 的模型與思考預設值 {#splash-defaults}

以下假設 Mac 上已有能提供 Qwen4 的 Splash 1.8.2，且只在本機回環介面提供免驗證的 API。這次在既有 `splash serve` 啟動命令加上 `--default-reasoning-effort high` 和 `--max-concurrent-requests 2`。

[兩個名稱很像的 Splash 參數](https://github.com/incoai/splash/blob/1.8.2/docs/server.md#default-reasoning-effort)會讓同一個請求得到不同結果。若只想讓沒指定強度的 Chat Completions 請求使用 `high`，選 `--default-reasoning-effort high`。這樣用戶端仍能送 `reasoning_effort: "low"` 降低強度，或送 `"none"` 關閉思考。`--reasoning-effort high` 則會強制所有請求使用 `high`。

用 `curl` 和 `jq` 查服務狀態就能核對這些值，這三行都不會送出生成請求。

```bash
base=http://localhost:8011
curl -fsS "$base/ready"
curl -fsS "$base/v1/models" | jq '.data[] | {id, max_model_len, reasoning}'
curl -fsS "$base/status" | jq '{
  capacity: .memory_plan.budget.concurrent_requests,
  waiting: .admission.waiting
}'
```

我會核對模型的 `reasoning.default` 是 `high`、`max_model_len` 是 `524288`，再看 `capacity` 是否為 `2`。有請求排隊時看 `waiting`。

設定選單之前也要看 `reasoning.efforts`。這台 Mac 的 Qwen4 回報 `low`、`high`、`xhigh`，代表[模型範本能區分的思考等級](https://github.com/incoai/splash/blob/1.8.2/docs/server.md#default-reasoning-effort)。關閉思考要明確送出 `none`，如果省略欄位，這台伺服器會套用預設的 `high`。

下文以 `qwen4-local` 代稱服務回傳的模型 ID，請換成自己的 `id`。`local-only` 只是本機免驗證範例的佔位字串。兩份設定都按這次有載入視覺投影檔的模型填寫，純文字模型請只保留 `text`，上下文長度也要跟服務一致。

## 設定 Pi 的模型與思考強度 {#pi-defaults}

先把 `splash` 加到 `~/.pi/agent/models.json` 的 `providers`，保留其他供應商。`thinkingFormat` 要用 `openai`，請求才會帶出對應的 `reasoning_effort`。`qwen-chat-template` 只會送出 `enable_thinking: true`，分不出 `low` 和 `high`。

```json
{
  "providers": {
    "splash": {
      "baseUrl": "http://localhost:8011/v1",
      "api": "openai-completions",
      "apiKey": "local-only",
      "authHeader": false,
      "compat": {
        "supportsStore": false,
        "supportsDeveloperRole": false,
        "supportsReasoningEffort": true,
        "thinkingFormat": "openai",
        "maxTokensField": "max_tokens"
      },
      "models": [
        {
          "id": "qwen4-local",
          "name": "Qwen4 Local",
          "reasoning": true,
          "thinkingLevelMap": {
            "off": "none",
            "minimal": null,
            "low": "low",
            "medium": null,
            "high": "high",
            "xhigh": "xhigh",
            "max": null
          },
          "input": ["text", "image"],
          "contextWindow": 524288,
          "maxTokens": 16384
        }
      ]
    }
  }
}
```

[Pi 的 `thinkingLevelMap`](https://docs.pi.dev/latest/models) 放在模型本身。上例把 `off` 轉成 `none`，並用 `null` 隱藏這個模型不需要的選項。執行 `pi --list-models qwen4-local` 確認 Pi 已列出模型，再把下列欄位合併到 [Pi 的設定檔](https://docs.pi.dev/latest/settings) `~/.pi/agent/settings.json`。注意 `defaultModel` 只填 ID，供應商已經填在 `defaultProvider`。

```json
{
  "defaultProvider": "splash",
  "defaultModel": "qwen4-local",
  "defaultThinkingLevel": "high"
}
```

也可以在 [Pi 的終端機介面](https://docs.pi.dev/latest/models)分別執行 `/model` 和 `/thinking`，在選單選中想要的項目後按 `Ctrl+S`，存成新對話的預設值。

## 在 OMP 指定模型和子代理 {#omp-model-roles}

這次使用 Pi 1.6.0 與 OMP 19.8.2。OMP 有自己的[模型設定格式](https://github.com/can1357/oh-my-pi/blob/v19.8.2/docs/models.md)，先用 `omp config path` 確認位置，再把下列供應商合併到 `~/.omp/agent/models.yml`。

```yaml
providers:
  splash:
    baseUrl: http://localhost:8011/v1
    api: openai-completions
    apiKey: local-only
    authHeader: false
    models:
      - id: qwen4-local
        name: Qwen4 Local
        input: [text, image]
        contextWindow: 524288
        maxTokens: 16384
        cost: {input: 0, output: 0, cacheRead: 0, cacheWrite: 0}
        thinking:
          mode: effort
          efforts: [low, high, xhigh]
          defaultLevel: high
          requiresEffort: false
        compat:
          supportsStore: false
          supportsDeveloperRole: false
          supportsReasoningEffort: true
          thinkingFormat: openai
          reasoningDisableMode: none-effort
          maxTokensField: max_tokens
```

OMP 用 `reasoningDisableMode: none-effort` 對應關閉思考。明確指定格式也能[避免 OMP 為了探測思考格式發出額外請求](https://github.com/can1357/oh-my-pi/blob/v19.8.2/docs/models.md#probed-thinking-controls)。

接著修改 `~/.omp/agent/config.yml`，保留原有的 `setupVersion` 和其他設定。我把主代理、子任務和輔助角色都指到同一個模型，避免主對話已切換，子任務卻繼續呼叫舊供應商。

```yaml
modelRoles:
  default: splash/qwen4-local
  task: splash/qwen4-local
  smol: splash/qwen4-local
  slow: splash/qwen4-local
  plan: splash/qwen4-local
  vision: splash/qwen4-local
  commit: splash/qwen4-local
  advisor: splash/qwen4-local
defaultThinkingLevel: high
edit:
  mode: hashline
lsp:
  enabled: true
  diagnosticsOnEdit: true
task:
  maxConcurrency: 2
```

先核對 OMP 讀到的模型，再從 Orca 開一個新的 OMP 對話，確認模型與思考強度。

```bash
omp models --no-extensions --json |
  jq '.models[] | select(.provider == "splash") | {selector, thinking}'
```

## 讓 OMP 用語言伺服器查程式碼 {#omp-language-servers}

OMP 已內建 LSP 用戶端，但還需要看得懂該語言的伺服器。**語言伺服器要裝在代理所在的電腦，並從專案根目錄啟動 OMP。** [OMP 的自動偵測](https://github.com/can1357/oh-my-pi/blob/v19.8.2/docs/lsp-config.md#auto-detection)會先看目前工作目錄的專案標記，再找能執行的語言伺服器。

| 專案語言 | 要準備什麼 |
| --- | --- |
| Python | [Pyright](https://github.com/microsoft/pyright/blob/main/docs/installation.md) 查定義和型別，可再加 Ruff 檢查程式碼風格 |
| TypeScript、JavaScript | TypeScript 7 用專案內的 `tsc --lsp --stdio`，不用再裝 `typescript-language-server` |
| C# | [csharp-ls](https://www.nuget.org/packages/csharp-ls/) |

終端機找得到語言伺服器，從 Orca 啟動的 OMP 卻可能因為 `PATH` 不同而找不到。這時在 `omp config path` 所指目錄的 `lsp.json` 填入絕對路徑，以 Pyright 為例：

```json
{
  "servers": {
    "pyright": { "command": "/path/to/pyright-langserver" }
  }
}
```

重開 OMP 後，請它查一個跨檔函式的定義與引用，再故意傳錯參數型別。兩項都有正確結果，才算設定完成。

## 用 Hashline 修改，讓子代理分工 {#hashline-edit}

[Hashline](https://github.com/can1357/oh-my-pi/blob/v19.8.2/packages/coding-agent/src/edit/hashline-compact.md) 讀檔時會取得 `[檔名#TAG]` 標記，再用它定位要改的行。如果中間有人存檔，先重讀取得新標記，再套用修改。

`task.maxConcurrency: 2` 約束的是 OMP 同時執行的子代理數。如果兩個代理要改同一批檔案，我會先分開 Git worktree，避免互相覆蓋。

**Splash 的兩個名額則由所有連到同一個服務的用戶端共用。** 假設 Pi 已占用一個名額，兩個子代理又同時送出推論請求，至少有一個請求要等。

## M4 Max 上的 Splash 雙請求實測 {#splash-pair-results}

2026 年 12 月 21 日，我用 M4 Max（40 核心 GPU、128 GiB 統一記憶體）跑 Qwen4-35B-A3B-Unbound Q6_K GGUF，搭配 DFlash2、BF16 KV cache。Splash 的記憶體預算設為 96 GiB，上下文上限為 512K。兩組都同時送出兩個請求，只改 [Splash 的並行上限](https://github.com/incoai/splash/blob/1.8.2/docs/server.md)。

| 思考強度 | 並行上限 | 兩個都完成（秒） | 合計 tokens/s | 較晚收到首個 token（秒） |
| --- | ---: | ---: | ---: | ---: |
| high | 1 | 2.862 | 178.90 | 1.647 |
| high | 2 | 2.008 | 255.04 | 0.181 |
| none | 1 | 2.471 | 207.16 | 1.307 |
| none | 2 | 1.742 | 293.92 | 0.167 |

我最有感的是第二個請求要等多久。`high` 下，較慢一方等到第一個 token 的時間從 1.647 秒降到 0.181 秒。不過串流的 `reasoning_content` 也算在內，畫面上的第一個答案字元可能更晚出現。

兩個請求合計輸出 512 tokens。開 `high` 時，完成時間縮短約 **29.9%**，合計吞吐量增加約 **42.6%**。這是同時服務兩個短請求的結果，無法由此推算單一請求的速度。兩組 Metal 記憶體峰值分別為 53.838 和 54.135 GiB，這次沒有測到兩份 512K 長文。

每種模式先暖機，再取多輪結果的中位數。每對請求同時送出，各自固定輸出 256 tokens，從送出開始計時，到最後一個串流結束為止。測試期間沒有其他推論服務占用 GPU。

如果還在挑選推論工具，可以接著看 [Apple Silicon 本機模型工具選型](apple-silicon-mlx-local-llm-tools.md)。
