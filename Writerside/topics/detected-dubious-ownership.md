# Git 偵測到儲存庫擁有者不同時怎麼查

出現 `detected dubious ownership` 時，先核對目前執行 Git 的身分、工作目錄的擁有者，以及它是否為預期的共用 checkout。容器掛載主機磁碟或使用不同帳號解壓縮檔案，都可能造成差異。

自己的 checkout 可先修正擁有者或以原本的身分操作。在確定為受信任且必須共用的儲存庫時，可把該目錄的完整路徑加入 `safe.directory`。應讓例外只涵蓋需要共用的路徑。以下命令可唯讀檢查已有例外及其所在的設定檔。

```bash
git config --show-origin --get-all safe.directory
```

[Git 對 safe.directory 的說明](https://git-scm.com/docs/git-config#Documentation/git-config.txt-safedirectory)
