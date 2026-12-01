# ABP.IO 新手教學 No.11 開發教學 第 10 部分&#xFF1A;書籍與作者的關係 {id="ABP-IO-Tutorial-No-11-Part-10-Books-Authors-Relationship"}

> 首次發表：2021-07-23

書與作者建立關聯後，列表顯示的是作者名稱，新增或編輯送出的卻是作者 ID。可以刻意準備兩位同名作者，確定下拉選單能保留選取的 ID，也確定編輯其他欄位後不會把關聯改到另一位。

既有資料是另一個檢查點。把作者外鍵設為必填前，先確認種子書籍與既有書籍都有有效作者。若遷移在加入外鍵時失敗，要核對資料填補順序；只改 Angular 模型無法解決資料庫約束。

[全篇索引](abp-io-tutorial-00-index.md) · [上一篇](ABP-IO-Tutorial-No-10-Part-9-Authors-User-Interface.md)

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/4.4.0/docs/en/Tutorials/Part-10.md)
