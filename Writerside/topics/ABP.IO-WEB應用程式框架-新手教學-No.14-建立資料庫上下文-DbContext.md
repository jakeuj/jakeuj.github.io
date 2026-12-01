# ABP.IO 新手教學 No.14 建立資料庫上下文 DbContext

> 首次發表：2021-07-19

舊樣板把資料表名稱與欄位設定集中在 BookStoreDbContextModelCreatingExtensions；模型有 App 前綴時，查資料庫也要使用映射後的表名。為書名設定的長度上限要和實際產生的 migration 一起核對。

把 Book 加進 DbContext 後，還要檢查它實際對應的資料表名稱、欄位長度與可否為空。以書名為例，DTO 的必填驗證能幫使用者及早發現錯誤，資料庫約束則保護從其他入口寫入的資料。

產生 migration 後，先讀產物中的表名、欄位與索引，再決定是否套用。只有 DbSet 屬性出現在 C# 裡，不代表目前使用的資料庫已經有該表。

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/4.4.0/docs/zh-Hans/Tutorials/Part-1.md)
