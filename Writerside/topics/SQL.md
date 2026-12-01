# SQL Server 資料庫清理前的核對

清理開發用資料庫前，先在目前連線列出伺服器名稱、資料庫名稱與狀態，再和工作單上的清單逐一核對。舊筆記的批次命令會中斷使用中的連線並直接刪除資料庫，以下保留可先執行的唯讀查詢。

```sql
SELECT @@SERVERNAME AS server_name, name, state_desc, user_access_desc
FROM sys.databases
WHERE database_id > 4
  AND name IN (N'ExampleDevA', N'ExampleDevB')
ORDER BY name;
```

請將兩個範例名稱替換成自己的清單。少了一列時，先檢查連線的執行個體、資料庫名稱與帳號可見範圍。實際移除前應確認相依服務已轉移，並驗證備份可以還原。 [Microsoft Learn 的 sys.databases 欄位說明](https://learn.microsoft.com/sql/relational-databases/system-catalog-views/sys-databases-transact-sql)

## 其他查詢筆記

- [使用 CTE 組織查詢](CTE.md)
- [檢查雜湊聯結的執行計畫](sql-server-option-hash-join.md)
