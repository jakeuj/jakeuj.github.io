# ASP.NET Core HTTPS 憑證

> 首次發表：2021-01-05

開啟本機 ASP.NET Core 專案時，如果瀏覽器顯示 `NET::ERR_CERT_AUTHORITY_INVALID`，先確認網址和憑證用途。這裡處理的是 localhost 開發站台；正式站台或反向代理提供的憑證應從對應的 HTTPS 端點排查。

## 先檢查，再決定是否變更信任 {id="check-trust"}

```bash
dotnet dev-certs https --check --trust
```

依 .NET 10 SDK 的命令說明，上述組合只檢查有效開發憑證及其信任狀態。若確定這是自己的開發機且要信任 SDK 的開發憑證，才使用 `dotnet dev-certs https --trust`，並依平台的信任提示操作。舊文建議一開始就用的 `--clean` 會移除開發憑證，可能影響同一使用者的其他專案。

若檢查已通過而瀏覽器仍報錯，重新啟動正在提供 HTTPS 的應用程式，核對實際使用的主機名稱、連接埠、啟動設定與憑證來源。瀏覽器的 HSTS 記錄與憑證信任是兩件事，清除其中一方不會讓另一方自動正確。本次在 macOS 核對命令說明，未修改系統信任。

[dotnet dev-certs 的檢查與清理選項](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-dev-certs) · [ASP.NET Core 的 HSTS 與 HTTPS 重新導向](HSTS-And-HTTPS-Redirection-In-ASP-NET-Core.md)
