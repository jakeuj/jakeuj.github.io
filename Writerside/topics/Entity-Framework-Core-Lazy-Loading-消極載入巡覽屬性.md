# EF Core 的巡覽屬性何時會載入？

<web-summary>用獨立 DbContext 和 SQLite 驗證 Include、明確載入和未啟用延遲載入時的結果。</web-summary>

> 首次發表：2021-06-09。更新日期：2026-12-01。

原筆記把 EF Core 說成會預設積極載入。實際上，只因類別宣告了巡覽屬性，查詢主實體時並不會自動查回所有相關資料。若同一個 DbContext 先前已追蹤相關實體，關聯修正也可能讓集合看起來已經有資料。

## 用新的 DbContext 比較

我在 macOS 使用 .NET SDK 10.0.401、EF Core 10.0.2 與 SQLite，建立含一篇 Post 的 Blog。資料準備完成後關閉原 DbContext，以下每組查詢各從新的 DbContext 開始，沒有啟用延遲載入。

| 查詢或操作 | 觀察結果 |
| --- | --- |
| 只執行 `db.Blogs.Single()` | 模型中初始化為空集合的 Posts 有 0 筆，巡覽項目的 IsLoaded 為 false |
| 接著執行 `db.Entry(blog).Collection(b => b.Posts).Load()` | Posts 變成 1 筆 |
| 在另一個新的 DbContext 執行 `db.Blogs.Include(b => b.Posts).Single()` | 取得 Blog 時 Posts 已有 1 筆 |

## 怎麼選

已知畫面需要哪些欄位時，可用投影直接取資料。需要主實體和關聯實體時，在查詢中明確使用 Include。取得主實體後才決定是否展開關聯，則可用明確載入。

延遲載入要另外設定。使用代理時，可覆寫的巡覽屬性只是必要條件之一。迴圈裡逐筆存取關聯可能發出多次查詢，應以 SQL 記錄核對往返次數。[EF Core 相關資料載入](https://learn.microsoft.com/en-us/ef/core/querying/related-data/)及[延遲載入文件](https://learn.microsoft.com/en-us/ef/core/querying/related-data/lazy)。
