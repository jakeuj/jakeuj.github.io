# ABP.IO 新手教學 No.10 開發教學 第 9 部分&#xFF1A;作者&#xFF1A;用戶界面 {id="ABP-IO-Tutorial-No-10-Part-9-Authors-User-Interface"}

> 首次發表：2021-07-23

作者管理畫面要讓列表、編輯視窗與後端資料各有清楚的責任。打開編輯時記錄選取列的 ID，關閉視窗後清理狀態。儲存成功再刷新列表，如果後端拒絕，保留輸入資料讓使用者可以修正。

先編輯作者甲，取消後新增作者乙，是一個很容易發現問題的操作順序。若前端把上一次的 ID 也送出，新增就可能走到編輯流程。接著測試重名時的 API 錯誤訊息是否仍能在畫面上看見。

[全篇索引](abp-io-tutorial-00-index.md) · [上一篇](ABP-IO-Tutorial-No-09-Part-8-Authors-Application-Service.md) · [下一篇](ABP-IO-Tutorial-No-11-Part-10-Books-Authors-Relationship.md)

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/4.4.0/docs/en/Tutorials/Part-9.md)
