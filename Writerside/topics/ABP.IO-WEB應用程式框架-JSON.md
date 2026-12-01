# ABP.IO WEB應用程式框架 JSON

> 首次發表：2023-01-13

在應用服務將物件寫成 JSON 時，先決定輸出的契約，再選序列化器。ABP 的 IJsonSerializer 讓呼叫端沿用模組設定。若契約包含日期或可為空的欄位，可以用固定測試資料序列化，再透過同一組設定讀回來，核對時區、欄位名稱與空值。

自動測試若只比較縮排或屬性排列順序，容易把無關差異當成失敗。外部 API 在意的是實際欄位及值，適合以解析後的 JSON 做斷言。

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/7.3.0/docs/en/JSON.md)
