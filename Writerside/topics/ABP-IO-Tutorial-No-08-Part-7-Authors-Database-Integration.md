# ABP.IO 新手教學 No.08 開發教學 第 7 部分&#xFF1A;作者&#xFF1A;數據庫集成 {id="ABP-IO-Tutorial-No-08-Part-7-Authors-Database-Integration"}

> 首次發表：2021-07-23

IAuthorRepository 在領域層描述需要哪些查詢，EF Core 實作則負責讓資料庫完成查找。依名稱找作者與取得分頁列表是兩種不同操作。資料量大時，先在查詢上完成過濾、排序和分頁，再取出資料。

建立資料表之後，核對 migration 是否包含預期的索引。若應用層要求名稱唯一，還需確認資料庫的唯一性及大小寫比較規則與領域判斷一致。用兩個大小寫不同的名字測一次，往往比只看模型設定容易發現環境差異。

[全篇索引](abp-io-tutorial-00-index.md) · [上一篇](ABP-IO-Tutorial-No-07-Part-6-Authors-Domain-Layer.md) · [下一篇](ABP-IO-Tutorial-No-09-Part-8-Authors-Application-Service.md)

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/4.4.0/docs/en/Tutorials/Part-7.md)
