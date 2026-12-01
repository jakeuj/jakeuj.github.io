# ABP.IO 新手教學 No.07 開發教學 第 6 部分 作者&#xFF1A;領域層 {id="ABP-IO-Tutorial-No-07-Part-6-Authors-Domain-Layer"}

> 首次發表：2021-07-23

作者名稱不可重複時，「能不能改名」需要知道其他作者的資料。把需要查詢的判斷集中在 AuthorManager，實體本身處理名稱長度等只靠自己就能驗證的條件，應用服務就不用在新增與修改各複製一份規則。

可用三個例子檢查：新增空名、改成另一位作者已使用的名稱，以及儲存時保留自己的原名。最後一種情況要排除本人的 ID。若多個請求可能同時新增同名作者，還要在持久層規劃對應的唯一性約束。

![WithData(...)方法用於向異常對象提供附加數據，這些數據稍後將用於本地化消息或用於其他目的。](dotblogs-acc54cd3-1627027997.jpg)

[全篇索引](abp-io-tutorial-00-index.md) · [上一篇](ABP.IO-WEB應用程式框架-新手教學-No.06-開發教學-第-5-部分-授權.md) · [下一篇](ABP-IO-Tutorial-No-08-Part-7-Authors-Database-Integration.md)

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/4.4.0/docs/en/Tutorials/Part-6.md)
