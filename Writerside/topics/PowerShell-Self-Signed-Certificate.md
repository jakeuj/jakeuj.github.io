# PowerShell 自簽憑證：區分 Azure P2S 的根憑證與用戶端憑證

<web-summary>說明 P2S 上傳的 CER、用戶端安裝的 PFX，以及簽發關係、私鑰和信任範圍的核對方式。</web-summary>

> 首次發表：2023-06-09

Azure VPN Gateway 的 P2S 如果使用憑證驗證，有兩個不同的角色。Gateway 需要知道信任哪個簽發者，用戶端則必須能證明自己持有該簽發者核發的用戶端憑證。把根憑證的公開部分裝到電腦，不能取代用戶端自己的私鑰。

| 用途 | 需要的內容 | 驗證方式 |
| --- | --- | --- |
| Gateway 的受信任根憑證 | 根憑證的公開資料，依 Azure 指示使用 Base-64 X.509 CER | 匯出前後核對主體與指紋，確認上傳的是根憑證。 |
| Windows 用戶端 | 已簽發的用戶端憑證、相應私鑰及必要憑證鏈；搬移時通常用受保護的 PFX | 在使用者的 Personal 憑證存放區核對私鑰存在、有效期限與 Client Authentication 用途。 |

Windows PowerShell 的 `New-SelfSignedCertificate` 可建立測試用根憑證，再用 `-Signer` 指定它來簽發用戶端憑證。照 Azure 的 P2S 範例核對根憑證用途、用戶端 EKU、演算法及存放區；一般 HTTPS 開發憑證的用法不同。將用戶端憑證匯出為 PFX 時使用互動式保護，避免把匯出密碼放入腳本或歷史記錄。

在環境已有多張同名憑證時，用指紋辨認要檢查的項目。先核對實際使用者與存放區，再查憑證鏈；只有管理員確認信任範圍後才部署新的根憑證。本次依微軟文件整理，未在 Windows 產生憑證或修改信任設定。

[Azure P2S 的 PowerShell 產生與匯出範例](https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-certificates-point-to-site) · [New-SelfSignedCertificate 參數](https://learn.microsoft.com/en-us/powershell/module/pki/new-selfsignedcertificate) · [原筆記參考的開發測試憑證文章](https://blog.miniasp.com/post/2018/04/24/Using-PowerShell-to-build-Self-Signed-Certificate)
