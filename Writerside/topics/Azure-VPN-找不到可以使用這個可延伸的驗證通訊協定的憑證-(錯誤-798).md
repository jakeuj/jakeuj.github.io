# Azure VPN 憑證錯誤 798

> 首次發表：2022-09-05

2022 年的筆記記下用戶端憑證過期後無法連線。Windows VPN 的 798 提示找不到適用於目前驗證方式的憑證，遇到同一代碼時可以先查用戶端，再決定要更新哪一張。

1. 在實際登入 VPN 的使用者帳號下，開啟個人憑證存放區。確認用戶端憑證在有效期內、有相對應的私鑰，且提供用戶端驗證用途。
2. 順著憑證鏈確認簽發者，與 Azure VPN Gateway 上信任的根憑證比對。只有用戶端憑證到期時，先判斷原本的簽發者是否仍有效並受信任。
3. 更換後重新連線，記下測試時間和錯誤碼。若已找到可用憑證但連線失敗，應依新的錯誤繼續排查。不要把用戶端的 PFX 傳到 Gateway 的根憑證欄位。

根憑證與用戶端憑證的角色、匯出格式已另整理成[PowerShell 與 P2S 憑證筆記](PowerShell-Self-Signed-Certificate.md)。本次依微軟文件整理，未重新建立 VPN 或匯出憑證。

[Azure VPN Gateway 的 P2S 用戶端憑證](https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-certificates-point-to-site)
