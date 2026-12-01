# ABP.IO 新手教學 No.03 開發教學 第 2 部分 圖書列表頁面

> 首次發表：2021-07-21

為了做出第一頁圖書列表，可以先把畫面拆成「送出查詢」與「呈現結果」。在瀏覽器觀察切換頁碼時送出的分頁參數，再對照 API 回傳的項目和總筆數。如果網路回應有資料但表格沒有列，優先查欄位名稱與元件的資料綁定。

服務端契約更新後，Angular 專案裡舊的服務代理可能還能編譯。只修畫面就容易掩蓋問題，最好重新生成代理，核對 API 回傳名稱，最後才調整顯示文字與本地化資源。

[全篇索引](abp-io-tutorial-00-index.md) · [上一篇](ABP.IO-WEB應用程式框架-新手教學-No.02-開發教學-第-1-部分-創建服務端.md) · [下一篇](ABP-IO-Tutorial-No-04-Part-3-Create-Update-Delete-Books.md)

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/4.4.0/docs/zh-Hans/Tutorials/Part-2.md)
