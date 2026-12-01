# ABP.IO 新手教學 No.09 開發教學 第 8 部分&#xFF1A;作者&#xFF1A;應用服務層 {id="ABP-IO-Tutorial-No-09-Part-8-Authors-Application-Service"}

> 首次發表：2021-07-23

作者管理的應用服務要同時處理查詢與命令。查列表時，先依輸入排序和分頁，再回傳總筆數；改名時則要經過領域層的名稱規則。若直接從 DTO 把新名稱覆寫到實體，便可能繞過重名檢查。

測試時先新增一位作者，保存回傳的 ID，更新後再由同一 ID 重新查詢。額外準備一位同名作者來驗證錯誤分支。這能區分 DTO 映射問題、權限不足，以及領域規則拒絕修改。

![數據註釋屬性可用於驗證 DTO。有關詳細信息，請參閱驗證文件。](dotblogs-f2f20135-1627030989.jpg)

[全篇索引](abp-io-tutorial-00-index.md) · [上一篇](ABP-IO-Tutorial-No-08-Part-7-Authors-Database-Integration.md) · [下一篇](ABP-IO-Tutorial-No-10-Part-9-Authors-User-Interface.md)

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/4.4.0/docs/en/Tutorials/Part-8.md)
