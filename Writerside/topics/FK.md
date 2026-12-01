# EF Core 一對一關聯的外鍵在哪一端

假設每張訂單最多有一張收據，而每張收據都屬於一張訂單。收據資料表上的 `OrderId` 指回訂單；建立訂單時仍可暫時沒有收據。

```c#
modelBuilder.Entity<Order>()
    .HasOne(order => order.Receipt)
    .WithOne(receipt => receipt.Order)
    .HasForeignKey<Receipt>(receipt => receipt.OrderId)
    .IsRequired();
```

這段放在 `OnModelCreating`。從 `Order` 開始描述關聯，泛型參數 `Receipt` 則指出保存外鍵的實體。產生遷移後可核對三處：收據有不可為空的外鍵、外鍵參照訂單主鍵，以及同一筆訂單不會對應兩張收據的唯一性約束。

若訂單可以有多張收據，訂單端的巡覽屬性需要改成集合，並依一對多關聯重新設定。舊文兩段範例都使用 `WithOne`，其中一段的小標題誤寫成一對多，已在這裡更正。 [Microsoft 的一對一關聯文件](https://learn.microsoft.com/zh-tw/ef/core/modeling/relationships/one-to-one)
