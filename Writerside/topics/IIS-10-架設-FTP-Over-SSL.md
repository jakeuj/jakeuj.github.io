# IIS 的 FTPS：從 534、530 到登入後無法列目錄

<web-summary>區分 FTPS 的 TLS 協商、身分驗證與被動資料連線，逐層排查 IIS 站台。</web-summary>

> 首次發表：2019-06-27

原筆記記了兩個不同階段的錯誤：534 出現在 TLS 設定，530 出現在登入。排查 IIS FTP 站台時，要先確認用戶端選的協定。明確式 FTPS 通常從控制連線的 TCP 21 開始，再協商 TLS。SFTP 使用 SSH，兩者的伺服器、埠及驗證流程不同。

| 現象 | 到哪裡查 |
| --- | --- |
| 還沒登入就遇到 534 或 TLS 失敗 | 核對用戶端的明確式 TLS、站台繫結、FTP SSL Settings 的憑證與控制通道原則。憑證名稱應符合連線主機，憑證鏈應受用戶端信任。 |
| 完成 TLS 後回 530 | 核對 FTP 驗證方式、授權規則、站台對應及目錄權限。舊頁的登入名稱格式與站台設定有關，請依該站台實際配置使用。 |
| 能登入但列目錄或傳檔逾時 | 查被動模式資料連線。IIS 的 FTP Firewall Support、主機防火牆及 NAT 需使用一致的被動埠範圍；對外公布的位址也要能從用戶端抵達。 |

測試時先登入，再列目錄，最後才傳一個小檔，記下第一個失敗的階段。若要求整段傳輸加密，控制與資料通道都要檢查。以上依 IIS 文件整理，本次未在 Windows Server 2022 或 2025 實測。

[微軟的 IIS FTP over SSL 設定](https://learn.microsoft.com/en-us/iis/publish/using-the-ftp-service/using-ftp-over-ssl-in-iis-7) · [IIS FTP 防火牆設定](https://learn.microsoft.com/en-us/iis/publish/using-the-ftp-service/configuring-ftp-firewall-settings-in-iis-7)
