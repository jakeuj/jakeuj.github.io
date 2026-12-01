# 在 WSL 的 Ubuntu 核對 APT 套件來源

舊版 Ubuntu 常將套件來源寫在 `/etc/apt/sources.list`；較新的安裝可能使用 `/etc/apt/sources.list.d/ubuntu.sources`。先確認實際存在的檔案，再查看需要調整的是哪個 Ubuntu 發行版與哪一組來源。

```bash
ls /etc/apt/sources.list /etc/apt/sources.list.d/
dpkg --print-architecture
```

決定換成台灣鏡像時，保留一份原設定，並確認鏡像提供該架構、版本代號及所需的套件區。只調整已核對的封存來源，另行保留安全性更新設定。執行 `sudo apt update` 後先看是否有簽章、發行版或找不到來源的錯誤，再安裝套件。 [Ubuntu Server 的套件管理文件](https://documentation.ubuntu.com/server/how-to/software/package-management/)
