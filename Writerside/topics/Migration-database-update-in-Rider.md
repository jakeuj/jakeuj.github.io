# 在 Rider 建立 EF Core migration 並更新資料庫

<web-summary>用 SQLite 實測 dotnet ef 的新增、產生 SQL 與更新流程，對照 Rider 的目標專案及啟動專案。</web-summary>

> 首次發表：2018-12-25

Rider 裡找不到 migration 寫去哪裡時，先分清楚兩個專案。`--project` 是要新增遷移檔的目標；`--startup-project` 是設計階段啟動、用來取得設定與 DbContext 的專案。兩者可以相同。多個 DbContext 共存時，再用 `--context` 限定本次操作。

```bash
dotnet ef dbcontext list
dotnet ef migrations add Initial --context NotesDb
dotnet ef migrations script --context NotesDb
dotnet ef database update --context NotesDb
dotnet ef migrations list --context NotesDb
```

在 macOS、.NET 10 與臨時的本機 SQLite 資料庫實測：Initial 產生遷移，SQL 有建立資料表，database update 套用成功，migrations list 可看到 Initial。正式環境先核對連線目的地並審閱 SQL；更新資料庫會更動 schema。

Rider 的 Entity Framework Core 操作提供對應的 migration 和 Update Database 視窗。若 CLI 能執行而視窗失敗，對照它選的啟動專案、目標專案、DbContext 及工具版本。若兩者都找不到 Context，先試 `dotnet ef dbcontext list`；啟動專案應能在設計階段建立 Context。本次測的是 CLI 路徑。

[Rider 的 Update Database](https://www.jetbrains.com/help/rider/EF_Core_update_database.html) · [EF Core CLI 參數](https://learn.microsoft.com/en-us/ef/core/cli/dotnet)
