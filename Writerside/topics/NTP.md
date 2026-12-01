# 檢查 Ubuntu 的 NTP 同步狀態

主機時間持續偏移時，先查是哪一個服務負責同步。使用 systemd-timesyncd 的主機可以先執行下列唯讀命令，查看同步狀態、目前選用的伺服器，以及服務最近有沒有回報逾時。

```bash
timedatectl status
timedatectl timesync-status
systemctl status systemd-timesyncd
```

如果實際使用 chrony，應查看 chrony 的來源與同步狀態。時間伺服器名稱能解析，只能證明 DNS 正常；若環境限制對外 UDP 123，先向網路管理者確認核准的內部 NTP 伺服器，再依所用服務設定。這裡保留舊環境的排查方向，目前網路狀態未確認。

[systemd-timesyncd 設定說明](https://www.freedesktop.org/software/systemd/man/latest/timesyncd.conf.html) · [舊筆記的參考文章](https://www.cnblogs.com/pipci/p/12833228.html)
