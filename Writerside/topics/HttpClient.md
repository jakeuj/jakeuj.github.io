# 在 JetBrains HTTP Client 用 .http 上傳檔案

把下面的請求存成 `.http`，並在同一個目錄放一份測試用的 `sample.pdf`。送出前把範例網址換成自己管理的測試端點，確認服務預期的表單欄位名稱是 `file`。

```http
POST https://api.example.org/upload
Content-Type: multipart/form-data; boundary=upload-example

--upload-example
Content-Disposition: form-data; name="file"; filename="sample.pdf"
Content-Type: application/pdf

< ./sample.pdf
--upload-example--
```

表單標頭與檔案之間保留一個空行。服務如果收到請求卻讀不到檔案，先比對欄位名稱及 boundary，再看服務端實際收到的檔案大小。 [JetBrains 的 HTTP 請求語法](https://www.jetbrains.com/help/idea/exploring-http-syntax.html)
