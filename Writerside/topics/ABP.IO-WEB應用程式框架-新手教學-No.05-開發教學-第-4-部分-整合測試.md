# ABP.IO 新手教學 No.05 開發教學 第 4 部分 整合測試

> 首次發表：2021-07-23

BookAppService 的測試應經過應用服務介面與測試資料庫，才能碰到映射、驗證和持久化的組合問題。測試資料可以分成兩種：穩定的種子資料適合驗證查詢，測試內產生的書則用來驗證新增與更新。

測新增時給書一個本案例專用的名稱，保存回傳的 ID，再用該 ID 查一次。若只斷言回傳 DTO 的名稱等於輸入，映射正確但資料沒有真正寫入時也可能通過。另用缺少必填值的輸入驗證失敗路徑，並避免讓測試依賴執行順序。

[全篇索引](abp-io-tutorial-00-index.md) · [上一篇](ABP-IO-Tutorial-No-04-Part-3-Create-Update-Delete-Books.md) · [下一篇](ABP.IO-WEB應用程式框架-新手教學-No.06-開發教學-第-5-部分-授權.md)

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/4.4.0/docs/zh-Hans/Tutorials/Part-4.md)
