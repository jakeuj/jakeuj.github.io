# ABP.IO 新手教學 No.02

> 首次發表：2021-07-21

這套 BookStore 筆記使用 Angular 與 EF Core，我先驗證後端 API。從一個書籍欄位往回追，比照著專案名稱猜用途快：領域實體保存資料，對外 DTO 決定哪些欄位能交給客戶端，應用服務把這兩種資料連起來。

啟動前先完成資料庫遷移，再啟動 HTTP Host，確認能查到書籍列表。若列表為空，先分辨種子資料有沒有寫入、現在連到哪個資料庫。舊版樣板還有 Redis 的連線設定，啟動問題應從實際報錯的相依服務著手。這一步先取得可驗證的 API，Angular 畫面留到下一篇。

[全篇索引](abp-io-tutorial-00-index.md) · [上一篇](ABP.IO-WEB應用程式框架-新手教學-No.01-快速開始.md) · [下一篇](ABP.IO-WEB應用程式框架-新手教學-No.03-開發教學-第-2-部分-圖書列表頁面.md)

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/4.4.0/docs/zh-Hans/Tutorials/Part-1.md)
