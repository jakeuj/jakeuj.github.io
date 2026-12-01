# Azure SQL Database：把既有資料庫加入彈性集區

<web-summary>從目標彈性集區的設定加入現有 Azure SQL Database，先核對邏輯伺服器及容量，再確認資料庫已使用預期的集區。</web-summary>

> 首次發表：2021-11-24。截圖保留當年的 Azure Portal 介面；現行入口依 Microsoft 文件核對。

我當時有一個用基本定價層建立的資料庫，一直在單一 DB 的「變更定價層」頁面找搬移選項。後來找到能走通的入口，是從**目標 SQL 彈性集區**進去，選要加入的資料庫。換成英文介面時，可以找 **Configure pool**。[Microsoft 的彈性集區管理說明](https://learn.microsoft.com/en-us/azure/azure-sql/database/elastic-pool-manage?view=azuresql)

## 加入之前先確認

先比對資料庫與集區所屬的 Azure SQL 邏輯伺服器。集區內的資料庫共用資源，同一訂用帳戶中名稱相似的兩個伺服器，仍是不同的目的地。再看集區剩餘儲存空間、每個資料庫的資源上限，以及幾個資料庫的負載高峰是否重疊。原本能單獨承受的尖峰，搬入後會占用同一份集區容量。[彈性集區的資源模型](https://learn.microsoft.com/en-us/azure/azure-sql/database/elastic-pool-overview?view=azuresql)

## 在 Portal 加入並核對

1. 開啟目標彈性集區，從概觀或設定進入 **Configure**。
2. 到資料庫清單選擇加入資料庫，勾選要移入的 DB。儲存前再對一次集區名稱與本次變更清單，因為同一個設定畫面的容量調整也能一起儲存。
3. 等操作完成，重開集區的資料庫清單，確認看得到該 DB。如果有多個同名測試環境，也可以用下面的唯讀查詢，核對資料庫實際指向的集區資源 ID。

```bash
az sql db show --resource-group RESOURCE_GROUP --server LOGICAL_SERVER \
  --name DATABASE_NAME --query elasticPoolId --output tsv
```

用實際資源名稱替換指令中的佔位文字。預期值的結尾是 `/elasticPools/集區名稱`。若沒有輸出，先核對目前選取的訂用帳戶、資料庫與搬移作業狀態，再判斷是否成功。

## 2021 年的操作畫面

我當年走的選單是「SQL 彈性集區 → 設定 → 資料庫 → 加入資料庫 → 儲存」。保留原圖，方便對照舊文件和當時的選單名稱。

![Azure SQL Server SQL 彈性集區 設定 資料庫 加入資料庫 勾選已準備好新增至此集區中的資料庫 儲存](dotblogs-4ad8b2bd-1637722129.jpg)
