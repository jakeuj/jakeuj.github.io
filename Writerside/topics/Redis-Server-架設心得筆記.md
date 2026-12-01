# Redis Server 架設心得筆記

> 首次發表：2015-12-24

2015 年我在 CentOS 上從原始碼編譯 Redis，先調整 yum 使用的鏡像站，再裝 GCC。編譯後有兩個要分清楚的檔案：`redis-server` 啟動服務，`redis-cli` 連到已經啟動的服務。把它們複製到執行路徑只會讓指令比較好找，開機啟動與資料目錄仍須個別設定。

## 在隔離的容器驗證連線 {id="local-ping"}

如果只是確認服務能不能回應，可以讓用戶端直接在容器內執行。下例使用自行指定名稱的臨時容器，沒有將 Redis 連接埠發布到主機。

```bash
docker run --name redis-note-check -d redis:7
docker exec redis-note-check redis-cli PING
```

預期回應是 `PONG`。它只證明這個服務能處理簡單命令。若要把快取當成需要保留的資料，還要測試資料卷、持久化設定及從備份還原。測試完可用 `docker stop redis-note-check` 停止容器。本文保留的是當年安裝經驗，本次未重建那台 CentOS 主機。

## 連線多時要觀察什麼 {id="connections"}

我當年的筆記記下了 Linux 的 `somaxconn`。這項設定涉及尚待應用程式接受的連線佇列；同時服務多少已連線的用戶端，還要看 Redis 設定、檔案描述元限制與實際負載。看到逾時時，先分辨是連線還沒建立，還是連上後執行命令太慢，再決定要量測哪一層。

[Redis 官方容器映像](https://hub.docker.com/_/redis) · [Redis 安裝文件](https://redis.io/docs/latest/operate/oss_and_stack/install/) · [舊筆記參考的 2015 年 Redis 管理文件](https://github.com/redis/redis-doc/blob/71b438b03b7d7969d7c7b207abd1cc24c20dd296/topics/admin.md)
