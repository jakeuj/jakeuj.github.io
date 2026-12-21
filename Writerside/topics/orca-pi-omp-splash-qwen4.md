# 在 Orca 用 Pi 和 OMP 跑本機 Qwen4，實測 Splash 並行效能

<web-summary>在 Orca 設定 Pi 與 Oh My Pi 的預設模型和思考強度，用 C# 驗證 LSP、Hashline 與子代理，再看 M4 Max 上的 Splash 同時處理兩個請求能省多少時間。</web-summary>

平常在 Orca 跟程式碼問答、改幾個檔案，我會繼續用 Pi。要讓代理查 C# 方法的引用位置、改完立即看編譯診斷，或把兩件查找工作分給子代理，我才會在 Orca 另開一個 Oh My Pi（OMP）對話。兩者都能直接連到 Splash，這條路徑不需要 oMLX。

我在 M4 Max 上把 Splash 的並行上限從 1 調到 2。開啟 `high` 思考時，兩個短請求都完成的時間中位數從 **2.862 秒降到 2.008 秒**。實際寫程式還有讀檔、執行工具和彙整結果的時間，所以我把代理功能和模型速度分開驗證。

## 在 Orca 選了模型，為什麼還要改 Pi？ {#orca-launch}

[Orca 的原生聊天介面](https://orca.dev/docs/agents/native-chat)可以直接啟動 Pi 或 OMP。到「設定 → 代理程式（Agents）」展開 Pi，選「聊天」，就能在 Orca 內使用 Pi，不必另外找一套 Pi GUI。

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

若希望 Orca 跟著 Pi 的預設值走，先清掉 Orca 裡固定的模型與思考參數，確認啟動命令沒有殘留 `--model` 或 `--thinking`。改完開**新對話**驗證，接續舊對話可能恢復原本的模型。打算移除 oMLX 時，我也會先檢查這幾個入口是否仍指向舊服務。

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

我會核對模型的 `reasoning.default` 是 `high`、`max_model_len` 是 `524288`，再看 `capacity` 是否為 `2`。有請求排隊時看 `waiting`，因為 `active_requests` 可能連等待中的請求也算進去。

下文以 `qwen4-local` 代稱服務回傳的模型 ID，請換成自己的 `id`。`local-only` 只是本機免驗證範例的佔位字串。兩份設定都按這次有載入視覺投影檔的模型填寫，純文字模型請只保留 `text`，上下文長度也要跟服務一致。

## 設定 Pi 的模型與思考強度 {#pi-defaults}

先把 `splash` 加到 `~/.pi/agent/models.json` 的 `providers`，保留其他供應商。這裡最容易漏掉的是 `thinkingFormat`。我用測試端點檢查 Pi 送出的內容，`qwen-chat-template` 在 `low` 和 `high` 都只送出 `enable_thinking: true`。改用 `openai` 後，請求才會帶出對應的 `reasoning_effort`。

```json
{
  "providers": {
    "splash": {
      "baseUrl": "http://localhost:8011/v1",
      "api": "openai-completions",
      "apiKey": "local-only",
      "authHeader": false,
      "compat": {
        "supportsDeveloperRole": false,
        "supportsReasoningEffort": true,
        "thinkingFormat": "openai"
      },
      "models": [
        {
          "id": "qwen4-local",
          "name": "Qwen4 Local",
          "reasoning": true,
          "input": ["text", "image"],
          "contextWindow": 524288,
          "maxTokens": 16384
        }
      ]
    }
  }
}
```

執行 `pi --list-models qwen4-local` 確認 Pi 已列出模型，再把下列欄位合併到 [Pi 的設定檔](https://docs.pi.dev/latest/settings) `~/.pi/agent/settings.json`。注意 `defaultModel` 只填 ID，供應商已經填在 `defaultProvider`。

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
          efforts: [low, medium, high]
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

先核對 OMP 讀到的模型，再從 Orca 開一個新的 OMP 對話，確認模型與思考強度。這次 Orca 的模型清單裡每筆 `isDefault` 都是 `false`，新對話卻正確選到 Splash 和 `high`。只查清單很容易誤判。

```bash
omp models --no-extensions --json |
  jq '.models[] | select(.provider == "splash") | {selector, thinking}'
orca agent models --agent omp --environment local --json |
  jq '.result.models[] | select(.id | startswith("splash/")) | {id, isDefault}'
```

## 用一個 C# 專案驗證 OMP 的三個功能 {#omp-csharp}

### LSP 能找到引用，也能分辨型別錯誤 {#csharp-lsp}

OMP 內建 Language Server Protocol（LSP）用戶端，解析 C# 還要有語言伺服器。我用 .NET 10 SDK，將 [csharp-ls 0.26.0](https://www.nuget.org/packages/csharp-ls/0.26.0) 安裝在獨立目錄。

```bash
dotnet --list-sdks
tools_dir="$HOME/.local/share/omp-tools/csharp-ls-0.26.0"
dotnet tool install csharp-ls --version 0.26.0 --tool-path "$tools_dir"
"$tools_dir/csharp-ls" --version
echo "$tools_dir/csharp-ls"
```

這台 Mac 沒有使用 OmniSharp。依照 [OMP 的 LSP 設定](https://github.com/can1357/oh-my-pi/blob/v19.8.2/docs/lsp-config.md)，在 `~/.omp/agent/lsp.json` 加入下列設定，把 `command` 換成上一步最後印出的絕對路徑。重新開啟 OMP，工作目錄選有方案檔或專案檔的目錄。

```json
{
  "servers": {
    "omnisharp": { "disabled": true },
    "csharp-ls": {
      "command": "/path/to/csharp-ls",
      "args": [],
      "fileTypes": [".cs"],
      "rootMarkers": ["*.sln", "*.slnx", "*.csproj"]
    }
  }
}
```

我在測試用的 class library 放了一個加法寫成減法的例子。

```C#
public static class Calculator
{
    public static int Add(int a, int b) => a - b;
    public static int Increment(int a) => Add(a, 1);
}
```

請 OMP 用 LSP 查 `Add`，應能定位宣告和 `Increment` 裡的呼叫。`a - b` 是合法的 `int` 運算，編譯器不會替我抓出算錯的問題。要確認診斷真的能回傳，我再故意把回傳式換成字串 `"broken"`，這時就能看到 `CS0029`。

### Hashline 用讀檔時的標記定位修改 {#hashline-edit}

接著請 OMP 只修正 `Add` 那一行。開啟 [Hashline](https://github.com/can1357/oh-my-pi/blob/v19.8.2/packages/coding-agent/src/edit/hashline-compact.md) 後，可以在工具紀錄看到它先讀檔取得 `[檔名#TAG]`，然後用 `PUT` 把回傳式改成 `a + b`。如果中間有人存檔，先重讀取得新標記，再套用修改。

最後確認差異只動到 `Add`、LSP 的 `CS0029` 消失，並執行 `dotnet build`。要驗證行為，再用 `Increment(2)` 應回傳 `3` 這個案例補測，原本的減法會回傳 `1`。

### 兩個 scout 是否都完成了工作 {#scout-tasks}

我在兩個測試檔各放一組不同的識別碼，請主代理同時派兩個唯讀的 `scout`，各讀一個檔案，再依檔名回報識別碼。驗收時我會看 `task` 是否建立兩個工作、兩者是否完成，以及最後的兩組答案是否都對。這次兩個 scout 都答對了。

`task.maxConcurrency: 2` 約束的是 OMP 同時執行的子代理數。主代理可以自行呼叫 `task`，這個測試不需要開 `task.autoParallel`。如果兩個代理要改同一批檔案，我會先分開 Git worktree，避免互相覆蓋。

**Splash 的兩個名額則由所有連到同一個服務的用戶端共用。** 假設 Pi 已占用一個名額，兩個 scout 又同時送出推論請求，至少有一個請求要等。另一個服務即使完全沒連 Splash，也可能同時使用這台 Mac 的 GPU。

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

### 怎麼排除背景負載和暖機時間 {#pair-method}

第一輪只看 Splash 收了幾筆請求，數量完全吻合，卻漏掉了 oMLX 正在同一張 GPU 上推論。那批數字我全部捨棄。重測期間抽查 131 次，oMLX 沒有監聽、ComfyUI 佇列沒有工作、Ollama 沒有載入模型。每輪 Splash 的請求計數也都從 0 增加到 16。

重測按 **2 → 1 → 2** 的順序啟動三次 Splash。每輪先測 `none` 再測 `high`，每種模式各跑四對，第一對只做暖機。含暖機共送出 48 筆請求。每種模式下，上限 1 留下三對，上限 2 合併前後兩輪的六對，各欄分別取中位數。

每對請求都透過 `/v1/chat/completions` 同時送出，請模型分別寫計算機與日曆的 C# 類別，各含 20 個方法與 XML 註解。固定 `temperature=0`、`seed=1218`，每筆用獨立的隨機 `cache_salt`，並以 `ignore_eos=true` 和 `max_tokens=256` 固定輸出量。計時從送出這一對請求開始，到最後一個串流結束為止，合計吞吐量就是 512 除以這段秒數。

固定輸出長度方便比較等待時間，卻可能截斷程式碼。要判斷 OMP 對開發有沒有幫助，我會回頭看它能否查到正確的引用、只改指定的程式碼，以及讓測試通過。

如果還在挑選推論工具，可以接著看 [Apple Silicon 本機模型工具選型](apple-silicon-mlx-local-llm-tools.md)。原本透過 oMLX 使用 Codex 的環境，則可以對照 [Codex App 與 oMLX 的設定](codex-app-omlx-qwen3-6-setup.md)，逐一確認還有哪些用戶端依賴舊服務。
