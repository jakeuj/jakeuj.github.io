# 在同一台電腦切換 GitHub 帳號

瀏覽器看得到專案，GitHub CLI 卻找不到時，先確認目前使用的帳號以及遠端主機。若事先已在 GitHub CLI 登入兩個帳號，可以在自己的終端機切換。

```bash
gh auth switch --hostname github.com --user ACCOUNT_NAME
gh api user --jq .login
```

第二行只顯示目前帳號名稱，可用來核對切換結果。Git 提交裡的作者名稱、HTTPS 使用的認證工具與 SSH 使用的金鑰是不同設定；CLI 顯示正確帳號後，如果 Git 仍無法讀取儲存庫，再依實際連線方式排查。 [GitHub CLI 的帳號切換說明](https://cli.github.com/manual/gh_auth_switch)
