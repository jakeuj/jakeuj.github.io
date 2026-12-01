# C# 讀取 URL 的 fragment：瀏覽器和伺服器各看得到什麼？

<web-summary>用 .NET 的 Uri.Fragment 和 PathAndQuery 比較完整網址與 HTTP 請求中可見的部分。</web-summary>

> 首次發表：2011-07-08。更新日期：2026-12-01。

早期整合外部登入時，我遇到網址的井字號後還有一段資料。能不能在 C# 讀取，取決於程式收到的是完整的 URI 字串，還是瀏覽器送到伺服器的請求。

## 給 Uri 一個完整網址

在 macOS、.NET SDK 10.0.401 執行以下程式，輸出依序是 `#details` 和 `/report?id=7`。

```c#
var uri = new Uri("https://example.org/report?id=7#details");
Console.WriteLine(uri.Fragment);
Console.WriteLine(uri.PathAndQuery);
```

第一個值來自傳進建構式的字串，包含井字號。第二個值只有路徑和查詢字串。如果拿不到原始網址字串，宣告一個 Uri 物件不會補回已經不存在的部分。[.NET Uri.Fragment 文件](https://learn.microsoft.com/en-us/dotnet/api/system.uri.fragment)

## ASP.NET 收到的請求

一般瀏覽器導覽會將 fragment 留在用戶端，伺服器收到的 HTTP 請求不包含它。若頁面確實需要讀取錨點，可在瀏覽器查看 `location.hash`；要把資料交給後端時，應由應用程式明確定義要傳送的欄位。登入整合請依提供者支援的流程處理，不要把回應內的敏感資料寫入日誌。[MDN 的 URI fragment 說明](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Fragment)
