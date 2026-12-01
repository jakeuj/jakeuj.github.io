# Ubuntu 22.04 的 xrdp：連不到、無法登入與黑畫面怎麼分

<web-summary>按 RDP 監聽、帳號驗證與桌面工作階段分段排查 Ubuntu 上的 xrdp 連線。</web-summary>

更新日期：2026-12-01

原始環境是 Ubuntu Desktop 22.04，從另一台電腦用 RDP 開啟遠端工作階段。以下依 [xrdp 專案說明](https://github.com/neutrinolabs/xrdp) 重新整理。不同 Ubuntu 版本的 GNOME 遠端桌面和 xrdp 是不同服務，先確認自己啟用的是哪一個。

![rdp.png](rdp.png){style="block"}

## 從 Ubuntu 主機開始查

```bash
systemctl status xrdp xrdp-sesman
ss -ltn | grep ':3389'
journalctl -u xrdp -u xrdp-sesman -b --no-pager
```

1. 尚未安裝 xrdp 的 Ubuntu 可從發行版套件安裝 `xrdp`，再核對服務狀態和用於 Xorg 工作階段的 `xorgxrdp` 套件。若埠號已有其他服務使用，先看其用途及設定。
2. 用戶端連不到登入畫面時，先查主機是否監聽及用戶端到主機的網路路徑。需要穿過防火牆時，將 RDP 來源限制在預期的內網或 VPN。
3. 已能看見登入畫面，但登入後立即斷線或黑屏時，記下時間，對照 `xrdp-sesman` 記錄和桌面工作階段。調整防火牆無法解決已經進到桌面啟動階段的問題。

原筆記還遇過色彩設定和套件更新的授權提示。先辨認是哪個桌面元件要求權限，保留原有授權範圍。若需求只是開啟本機 WSL 裡的一個 GUI 程式，可參考 [WSLg 與 VcXsrv](GUI-VcXsrv.md)。本次未在 Ubuntu 重跑。
