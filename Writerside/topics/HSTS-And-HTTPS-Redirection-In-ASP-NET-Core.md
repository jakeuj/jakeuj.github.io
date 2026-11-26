# ASP.NET Core 的 HSTS 與 HTTPS 重新導向

<web-summary>分清楚 ASP.NET Core 的 UseHttpsRedirection 和 UseHsts，並用 curl 驗證轉址、HSTS 標頭與反向代理設定。</web-summary>

> 首次發表：2019-12-18
>
> **更新日期：** 2026-11-26

---

ASP.NET Core 網站如果同時接受 HTTP 和 HTTPS，可以用 `UseHttpsRedirection()` 把收到的 HTTP 請求導向 HTTPS。正式環境再用 `UseHsts()` 在 HTTPS 回應加入 `Strict-Transport-Security` 標頭，讓支援 HSTS 的瀏覽器在指定期限內直接用 HTTPS 連線。

## 第一次輸入 HTTP 網址時會發生什麼 {id="first-http-request"}

| 時機 | 行為 |
| --- | --- |
| 瀏覽器還沒有該網域的 HSTS 政策，並送出 HTTP 請求 | `UseHttpsRedirection()` 預設回 `307 Temporary Redirect`，並由 `Location` 指定 HTTPS 網址。 |
| 瀏覽器收到有效的 HTTPS 回應 | 如果回應帶有 `Strict-Transport-Security`，瀏覽器會按主機名稱記住政策。`max-age` 以秒數指定有效期。 |
| 瀏覽器已記住 HSTS 政策 | 在政策有效期間，瀏覽器會先把該網域的 HTTP 網址升級為 HTTPS，再送出請求，因此這次連線省去伺服器的轉址往返。 |

第一次連線若直接使用 HTTPS，瀏覽器也可以從回應取得政策。HSTS 政策按主機名稱儲存在瀏覽器，可以用同一個主機的後續 HTTPS 回應更新。

## 在 Program.cs 啟用 HTTPS 重新導向與 HSTS {id="program-cs"}

以下以 .NET 10 LTS 為例。.NET 8 已於 2026-11-10 結束支援。先設定可用的 HTTPS 監聽端點與憑證。若要接住輸入 `http://` 的訪客，也要讓 Kestrel 或網站入口接受 HTTP 請求。

```csharp
var builder = WebApplication.CreateBuilder(args);

builder.Services.AddHsts(options =>
{
    options.MaxAge = TimeSpan.FromHours(1);
});

var app = builder.Build();

if (app.Environment.IsProduction())
{
    app.UseHsts();
}

app.UseHttpsRedirection();
app.MapGet("/", () => "OK");
app.Run();
```

範例只在 `Production` 加 HSTS 標頭，適合先在正式環境用短效政策驗證。要在其他環境測試 HSTS，先確認該網域的 HTTPS 可用，再調整環境條件。ASP.NET Core 預設排除 `localhost`、`127.0.0.1` 和 `::1`，本機測試可改用獨立的測試主機名檢查標頭。

如果日誌出現 `Failed to determine the https port for redirect`，先確認 HTTPS 端點已監聽。需要明確指定轉址目標 port 時，可以設 `HttpsRedirectionOptions.HttpsPort` 或 `ASPNETCORE_HTTPS_PORT`。

## TLS 在反向代理終止時 {id="reverse-proxy"}

如果入口代理已負責 HTTP 轉 HTTPS，也可以在同一個入口送出 HSTS 標頭。從外部網域驗證兩個回應即可：HTTP 回應的 `Location` 指向 HTTPS，HTTPS 回應有一個預期的 `Strict-Transport-Security` 標頭。

如果要讓 ASP.NET Core 負責其中一項，且代理與應用程式之間走 HTTP，讓代理送出原始協定的 `X-Forwarded-Proto`。在 ASP.NET Core 設定 `UseForwardedHeaders()` 處理這個標頭，並用 `KnownProxies` 指定信任的代理 IP，再把它放在 `UseHsts()` 和 `UseHttpsRedirection()` 前面。這樣後端的 `Request.Scheme` 才會反映訪客實際使用的協定。

如果 HTTPS 網址一直被導向同一個 HTTPS 網址，先檢查代理有沒有送出 `X-Forwarded-Proto: https`，以及應用程式有沒有接受來自該代理的標頭。

## 用 curl 分開驗證 HTTP 與 HTTPS {id="verify-with-curl"}

把 `app.example.com` 換成網站的公開網域。兩次都只看第一個回應，這樣能分清楚哪一步回了哪個標頭。

```bash
curl -sS -D - -o /dev/null 'http://app.example.com/?check=1'
curl -sS -D - -o /dev/null 'https://app.example.com/?check=1'
```

- **HTTP** 應回轉址狀態碼，`Location` 應保留原本的路徑與查詢參數。使用範例的 `UseHttpsRedirection()` 時，會看到 `307`。
- **HTTPS** 應可正常連線。使用範例的 HSTS 設定時，成功回應會帶有 `Strict-Transport-Security: max-age=3600`。

## 何時延長 max-age 或考慮預載 {id="rollout-and-preload"}

先用較短的 `max-age` 觀察，再依維運需求逐步延長。要加 `includeSubDomains`，先確認所有會用到的子網域都能用 HTTPS，包括委外維護或只在內部使用的站點。要清除瀏覽器已記住的動態政策，可以讓瀏覽器再收到一次有效的 HTTPS 回應，並送出 `Strict-Transport-Security: max-age=0`。

預載清單讓採用該清單的瀏覽器在第一次連線前就知道該用 HTTPS。若確定需要預載，先查清單的資格和移除條件。設定 `Preload = true` 會在回應加上 `preload` 指令，接著還要提交網域並等瀏覽器發行更新。

## 參考資料 {id="references"}

- [Microsoft Learn：在 ASP.NET Core 強制使用 HTTPS](https://learn.microsoft.com/en-us/aspnet/core/security/enforcing-ssl?view=aspnetcore-10.0)
- [Microsoft Learn：在 ASP.NET Core 設定反向代理和負載平衡器](https://learn.microsoft.com/en-us/aspnet/core/host-and-deploy/proxy-load-balancer?view=aspnetcore-10.0)
- [.NET 版本支援政策](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core)
- [RFC 6797：HTTP Strict Transport Security](https://www.rfc-editor.org/rfc/rfc6797)
- [HSTS 預載清單的加入與移除條件](https://hstspreload.org/)
- [ASP.NET Core HTTPS 開發憑證](信任-Windows-和-macOS-上的-ASP.NET-Core-HTTPS-開發憑證.md)
