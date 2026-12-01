# WSL 2 的 Linux 視窗怎麼顯示？從 WSLg 查到 VcXsrv

<web-summary>在 Windows 先辨認 WSL 版本，再從 DISPLAY、Wayland 與一個小視窗查出 Linux GUI 卡在哪一層。</web-summary>

更新日期：2026-12-01

這份筆記最早用 Windows 上的 VcXsrv 顯示 Linux 視窗。Windows 11 或 Windows 10 組建 19044 以上搭配 WSL 2 時，可以先用內建的 WSLg，省去另外設定 X Server 的步驟。以下按微軟文件整理，本次未在 Windows 重跑。

## 先讓一個視窗出來

1. 在 Windows 的 PowerShell 執行 `wsl --version` 與 `wsl -l -v`。前者列安裝元件，後者顯示每個發行版使用 WSL 1 或 2。舊版 WSL 若未提供第一個參數，可依文件更新 WSL。
2. 從清單開啟要測的 WSL 2 發行版，在 Linux shell 執行 `printenv DISPLAY WAYLAND_DISPLAY`。若以前在 shell 啟動檔手動設定過 `DISPLAY`，先檢查那一行是否蓋掉 WSLg 傳入的值。
3. 在 Ubuntu 可用 `sudo apt install x11-apps` 安裝測試程式，再執行 `xclock`。時鐘能開，表示這個工作階段可顯示 X11 視窗。只有個別程式出錯時，再查該程式選用的圖形後端。

## 既有環境使用 VcXsrv

VcXsrv 跑在 Windows，Linux 應用則連到 `DISPLAY` 指定的位置。看到 `Authorization required` 時，先核對顯示器編號及 X Server 的授權設定。舊筆記中的 NAT 主機位址只適用於相同網路模式。長期把位址寫入 `.bashrc`，切回 WSLg 時也會一起套用。

想登入另一台 Ubuntu 的完整桌面，可接著看 [xrdp 筆記](Remote-Desktop.md)。[Microsoft 的 WSL GUI 文件](https://learn.microsoft.com/en-us/windows/wsl/tutorials/gui-apps)列有 Windows 與圖形驅動的先決條件。
