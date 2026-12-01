# Ubuntu 用 systemd 啟動 Python 虛擬環境中的服務

<web-summary>將 venv、工作目錄與執行帳號寫進 systemd unit，並用 journalctl 區分路徑、權限與程式錯誤。</web-summary>

> 首次發表：2023-10-04

透過終端機啟動正常，開機後卻找不到套件，常見的差異是執行服務的那個 Python。systemd 可以直接啟動虛擬環境裡的直譯器。以下假設既有服務帳號叫 `notes`、程式放在 `/srv/notes`，是會在前景持續執行的程序。

```ini
[Unit]
Description=Notes Python service

[Service]
Type=simple
User=notes
WorkingDirectory=/srv/notes
ExecStart=/srv/notes/.venv/bin/python /srv/notes/main.py
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```

將 unit 存為 `/etc/systemd/system/notes.service`。確認該帳號能讀取工作目錄、執行直譯器及寫入應用程式需要的資料目錄。設定變更後依序執行：

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now notes.service
systemctl status notes.service
journalctl -u notes.service -b --no-pager
```

`enable` 設定下次開機要啟動，`--now` 同時啟動本次服務。若記錄顯示檔案不存在，對照 ExecStart 與虛擬環境是否被移動；若程式啟動後才退出，先讀該次 traceback。一次執行就應結束的批次工作，可另選 oneshot 服務與 timer。本文依 systemd 文件整理，本次未在 Ubuntu 重開機驗證。

[systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) · [舊筆記參考的 systemd 服務教學](https://blog.gtwang.org/linux/linux-create-systemd-service-unit-for-python-echo-server-tutorial-examples/)
