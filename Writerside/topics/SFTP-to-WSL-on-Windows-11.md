# Windows 11 透過 SFTP 連到自己的 WSL

<web-summary>先驗證 WSL 裡的 SSH 服務，再分辨 localhost、WSL2 NAT 與鏡像網路的連線範圍。</web-summary>

> 首次發表：2022-06-01

若只想在同一台 Windows 編輯 WSL 裡的程式，可以直接用 VS Code 的 WSL 擴充套件開啟 Linux 資料夾。需要用 SFTP 用戶端測試傳輸時，WSL 裡必須有提供 SFTP 子系統的 SSH 伺服器。

在 Ubuntu 安裝並啟用 OpenSSH Server 後，若要和 Windows 本身的 SSH 服務區分，可在 WSL 的 sshd 設定使用獨立埠，例如 `Port 2222`。先在 WSL 以 `sudo sshd -t` 驗證語法，再依該發行版的服務管理方式重載。用 `ss -ltn` 核對監聽埠。

```powershell
sftp -P 2222 linuxuser@localhost
```

以 WSL 內實際存在的 Linux 使用者取代範例帳號。第一次連線前，核對伺服器主機金鑰指紋。若 localhost 就連不上，先查 WSL 是否運作、哪個服務占用埠，再查用戶端設定。若本機成功、其他電腦失敗，兩者測的是不同路徑。

WSL2 的 NAT 與 mirrored 模式對區域網路連入的行為不同，鏡像網路還受 Windows 與 Hyper-V 防火牆約束。本機檔案交換通常只需 localhost。以上依微軟文件整理，本次未在 Windows 11 測試遠端連入。

[WSL 網路模式](https://learn.microsoft.com/en-us/windows/wsl/networking) · [VS Code：在 WSL 開發](https://code.visualstudio.com/docs/remote/wsl)
