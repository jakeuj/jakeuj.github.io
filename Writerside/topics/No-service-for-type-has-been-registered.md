# .NET DI 找不到已註冊服務時，先核對型別

出現 `No service for type … has been registered`，先讀出例外點名的完整型別，並在實際啟動的應用程式裡找出誰向容器要求它。若建構式要求介面，而啟動程式只註冊具體類別，容器仍然找不到那個介面。

EF Core 專案可以拆成兩步核對。先確認 `AddDbContext<AppDbContext>` 使用的型別和建構式要求的一致，再看 `AppDbContext` 是否接受 `DbContextOptions<AppDbContext>`。實體的 `DbSet<Product>` 屬於資料模型；在模型加入屬性無法補上缺少的服務註冊。

若只有測試失敗，檢查測試主機是否載入了相同的註冊程式，並在一次服務範圍內解析相同型別。查詢資料前就能重現的例外，可先集中檢查 DI。 [Microsoft Learn 的 DbContext 設定說明](https://learn.microsoft.com/zh-tw/ef/core/dbcontext-configuration/)
