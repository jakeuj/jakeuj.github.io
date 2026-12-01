# ABP.IO 新手教學 No.06 開發教學  第 5 部分 授權

> 首次發表：2021-07-23

書店列表能讀並不代表帳號可以新增或刪除書籍。讓讀取、建立、更新、刪除各自對應權限，可用一個只有閱讀權的角色驗證行為：列表應能載入，並且直接呼叫變更操作時，後端應拒絕。

如果前端按鈕消失但 API 仍成功，缺的是伺服器端檢查；如果 API 正確拒絕但按鈕仍顯示，則核對前端使用的權限名稱與目前使用者的授權資料。

[全篇索引](abp-io-tutorial-00-index.md) · [上一篇](ABP.IO-WEB應用程式框架-新手教學-No.05-開發教學-第-4-部分-整合測試.md) · [下一篇](ABP-IO-Tutorial-No-07-Part-6-Authors-Domain-Layer.md)

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/4.4.0/docs/en/Tutorials/Part-5.md)
