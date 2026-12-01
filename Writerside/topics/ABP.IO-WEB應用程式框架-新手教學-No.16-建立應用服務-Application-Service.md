# ABP.IO 新手教學 No.16 建立應用服務 Application Service

> 首次發表：2021-07-19

原專案把同一功能相關的 DTO、映射與應用服務分別放在各層的 Books 資料夾，這樣新增第二種實體時容易對照檔案。以 BookStoreAppService 做基底並實作 IBookAppService 後，先在 Swagger 確認方法出現在預期路由，再用一筆已知資料驗證映射。

我在這篇刻意先寫一般應用服務，好把對外契約、DTO 映射及資料存取分開看。先定義服務能接受和回傳的型別，再從 HTTP Host 的 Swagger 呼叫它。若查得到實體但回傳 DTO 缺欄位，檢查映射設定與來源資料；若 Swagger 找不到操作，回頭確認服務與 Host 的模組相依。

![Swagger UI](dotblogs-bff36275-1626690589.jpg)

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/4.4.0/docs/zh-Hans/Tutorials/Part-1.md)
