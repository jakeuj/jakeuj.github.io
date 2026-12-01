# IIS Hosting Bundle 安裝後仍無法啟動 ASP.NET Core 怎麼查

<web-summary>從 ANCM、應用程式的目標框架及託管模式區分 IIS 500.19、500.30 與 502.5。</web-summary>

> 首次發表：2021-05-10

要讓 IIS 接手 ASP.NET Core 網站，先確認伺服器已安裝 IIS，再安裝對應的 Windows Hosting Bundle。Bundle 會安裝 ASP.NET Core Module（ANCM），讓 IIS 能辨識發佈目錄中 web.config 的 aspNetCore 區段。若順序顛倒，微軟建議在安裝 IIS 後修復或再執行一次 Bundle 安裝程式。

**先看發佈方式。** Framework-dependent 的網站需要伺服器上有相容的共用執行階段，先看應用程式的 runtimeconfig.json，再用 `dotnet --list-runtimes` 對照 major 版本。Self-contained 把執行階段隨應用程式發佈，透過 IIS 託管時仍需 ANCM。若同機有多個 .NET 版本，要逐一核對各網站的目標與程序位元數。

| 畫面 | 第一個檢查點 |
| --- | --- |
| 500.19 | 查 IIS 詳細錯誤的組態檔、行號與 HRESULT。無法辨識 aspNetCore、設定重複或檔案權限不足都可能出現此碼。 |
| 500.30 | In-process 應用程式啟動失敗。查 Windows 應用程式事件記錄，再從發佈目錄啟動程式，觀察設定與相依服務的錯誤。 |
| 502.5 | Out-of-process 的後端程序沒能啟動或接受連線。核對 processPath、arguments、實際檔案及該服務帳號可用的環境。 |

在維護時段依官方程序重新啟動相關服務，並用同一網址重測。變更共用 IIS 服務前也要考慮其他網站。以上依 Microsoft Learn 整理，本次未在 Windows Server 實測。

[Hosting Bundle 安裝與修復](https://learn.microsoft.com/en-us/aspnet/core/host-and-deploy/iis/hosting-bundle?view=aspnetcore-10.0) · [IIS 啟動錯誤參考](https://learn.microsoft.com/en-us/aspnet/core/host-and-deploy/azure-iis-errors-reference?view=aspnetcore-10.0) · [舊筆記參考的 IIS 部署文章](https://blog.johnwu.cc/article/iis-run-asp-net-core.html)
