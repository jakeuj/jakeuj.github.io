# ABP.IO WEB應用程式框架 快取 cache

> 首次發表：2023-08-29

舊專案想快取 Product DTO 時，可以先定義鍵，例如「產品 ID 與顯示語言」，再決定多久失效。若查詢會隨租戶或語言改變，兩次輸入不同卻拿到同一筆結果，應先檢查鍵與租戶上下文。快取物件只保存可重新取得的資料。

ABP 的泛型 IDistributedCache 可把讀寫型別固定下來。測試時先查一次、更新來源資料，再讓快取失效並重查；三個時間點能分辨是查詢錯誤、序列化不一致，還是舊值仍在有效期限內。

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/7.3.0/docs/en/Caching.md)
