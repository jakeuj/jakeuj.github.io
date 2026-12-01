# DotNet Core Redis Timeout

<web-summary>壓測遇到 StackExchange.Redis 逾時時，對照 Redis 命令佇列與 .NET 執行緒集區，分辨用戶端排隊和伺服器延遲。</web-summary>

> 首次發表：2018-07-18

2018 年在約一千個請求的壓測裡，我碰到 Redis 逾時。換過前端 Web 伺服器後仍能遇到同樣的問題。當年的記錄看過 dotnet 程序的執行緒數，也試過調整 ThreadPool 的最小執行緒數；沒有留下足以證明單一根因的延遲分布。

## 怎麼區分是哪裡在等 {id="measure-timeouts"}

保留第一次逾時的操作名稱與時間，再比較同時段的用戶端 CPU、執行緒集區佇列長度，以及 Redis 端的命令延遲。若應用程式佇列變長而 Redis 端操作很快，先找出同步等待非同步工作或長時間占用工作執行緒的程式碼。如果慢的是 Redis 命令本身，增加 .NET 執行緒只會讓更多呼叫一起等待。

`ThreadPool.SetMinThreads` 影響整個程序。測試前記下原值，以相同負載比較錯誤率、尾端延遲與 CPU，再決定是否保留。舊筆記觀察到的執行緒增加速度只適用於當次環境。

[StackExchange.Redis 的逾時診斷](https://github.com/StackExchange/StackExchange.Redis/blob/main/docs/Timeouts.md) · [ThreadPool.SetMinThreads 的影響與注意事項](https://learn.microsoft.com/en-us/dotnet/api/system.threading.threadpool.setminthreads)
