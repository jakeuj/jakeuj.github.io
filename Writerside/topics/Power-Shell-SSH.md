# Windows Terminal 用 OpenSSH 連 Linux：把主機設定集中在 SSH config

<web-summary>用一個 SSH 主機別名共用 PowerShell 與 Windows Terminal 設定，並檢查公鑰驗證卡在哪一步。</web-summary>

更新日期：2026-12-01

在 Windows Terminal 建立設定檔前，先讓相同的 SSH 命令在普通 PowerShell 成功一次。這樣可以分辨失敗的是 SSH 連線，還是終端機設定檔。

## 設定 SSH 主機別名

以已獲授權的 Linux 主機為例，在個人 SSH 設定檔 `~/.ssh/config` 加入以下內容，再換成實際主機與帳號。若指定金鑰，使用你已為該主機準備的檔案路徑。

```text
Host dev-linux
    HostName dev.example.com
    User developer
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

Linux 帳號的 `~/.ssh/authorized_keys` 需要對應的公鑰；私鑰留在用戶端。第一次連線前，從主機管理者提供的可信管道核對主機指紋。[Microsoft OpenSSH 金鑰管理](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_keymanagement)

## 先在 PowerShell 測，再接到選單

1. 用 `Get-Command ssh` 確認 OpenSSH 用戶端可用。執行 `ssh -G dev-linux` 可檢視別名展開後的設定。
2. 執行 `ssh dev-linux`。連線逾時先查網路與監聽埠；若是 `Permission denied (publickey)`，再查帳號、選用的金鑰與伺服器端公鑰。
3. 在 Windows Terminal 新增設定檔，把命令列填為 `ssh.exe dev-linux`。日後更改主機位址或金鑰，修改 SSH 設定檔即可。

![ps-ssh.png](ps-ssh.png){style="block"}

Windows 的介面流程依文件與原筆記整理，本次未連入遠端主機。若要用 圖形桌面，可參考 [Ubuntu 的 xrdp](Remote-Desktop.md)。
