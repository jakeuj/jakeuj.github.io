# Azure App Service 上的 DELETE 失敗：從 IIS 狀態碼找原因

<web-summary>Windows App Service 部署 REST API 後若只有 DELETE 失敗，先分辨 IIS 的 404.6、405 與瀏覽器的 OPTIONS 預檢，再決定要檢查哪一層。</web-summary>

> 首次發表：2021-10-12。2026-12-01 依 IIS 文件補充診斷步驟；原案例未留下子狀態碼。

當年的現象是 API 在本機開發環境能用，發到 Azure App Service 後，刪除功能卻失敗。我留下了一段允許 `DELETE` 的 `web.config`。重遇這個問題時，先看是哪一層回應，才能知道那段設定是否適用。本文的 IIS 設定適用於 Windows App Service。

## 先看哪一個請求失敗

| 線索 | 下一步 |
| --- | --- |
| IIS 存取紀錄是 `404.6` | 這個子狀態代表 IIS 的 Request Filtering 拒絕了 HTTP 動詞。檢查站台對 `DELETE` 的允許或拒絕規則。 |
| 回應是 `405 Method Not Allowed` | 核對應用程式是否在這條路由註冊了 `DELETE`。如果路由正確，再查 IIS handler mapping，確認是否由 WebDAV 等其他 handler 先接手。 |
| 瀏覽器 Network 只有失敗的 `OPTIONS` | 跨來源預檢尚未通過，瀏覽器可能根本沒送出 `DELETE`。先看預檢回應是否允許該來源與方法。 |
| API 已留下對應請求與業務錯誤 | 請求已到了應用程式，接著查授權、資源是否存在，以及應用程式自己的回應。 |

## 當年留下的設定

下列是原筆記的 IIS 設定片段。`verbs` 裡的規則只處理動詞篩選；`applyToWebDAV="false"` 指這組動詞規則不套用於 WebDAV 請求。若查到 405 來自 handler 衝突，應沿著 handler 的順序查下去。[IIS 的 verbs 設定](https://learn.microsoft.com/en-us/iis/configuration/system.webserver/security/requestfiltering/verbs/) · [Microsoft 的 IIS 405 排查範例](https://learn.microsoft.com/en-us/aspnet/web-api/overview/testing-and-debugging/troubleshooting-http-405-errors-after-publishing-web-api-applications)

```xml
<configuration>
  <system.webServer>
    <security>
      <requestFiltering>
        <verbs applyToWebDAV="false">
          <add verb="DELETE" allowed="true" />
        </verbs>
      </requestFiltering>
    </security>
  </system.webServer>
</configuration>
```

修改前留一筆失敗請求的路徑、方法和狀態碼。確認原因後，在測試環境用可刪除的測試資料重做一次，比對 IIS 與 API 的紀錄，並確認該筆測試資料的最後狀態。[原稿參考的 App Service 案例](https://www.cnblogs.com/lulight/p/15092019.html)
