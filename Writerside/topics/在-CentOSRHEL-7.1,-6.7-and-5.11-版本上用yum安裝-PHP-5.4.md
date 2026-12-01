# 在 CentOS/RHEL 7.1, 6.7 and 5.11 版本上用yum安裝  PHP 5.4

> 首次發表：2016-08-01

這是 2016 年維護舊 PHP 主機時留下的版本記錄。當年的做法用 yum 啟用額外套件庫，再從該套件庫安裝 PHP。接手同年代的主機時，可以先用以下唯讀指令分辨命令列正在跑的版本、RPM 安裝紀錄和已啟用的套件庫。

```bash
php -v
rpm -q php php-cli
yum repolist enabled
```

若網站與命令列顯示的版本不同，請另查 Web 伺服器實際連到的 PHP-FPM 服務或載入的模組。PHP 5.4 已結束上游維護。要搬遷既有應用，可以先列出使用中的擴充套件，再在隔離的測試環境驗證新版 PHP 的相容性。舊套件庫網址和 2016 年的安裝輸出不適合作為今天的安裝依據。

[PHP 已停止支援的版本](https://www.php.net/eol.php) · [舊文參考的 CADCH 套件安裝文章](https://www.cadch.com/modules/news/article.php?storyid=227)
