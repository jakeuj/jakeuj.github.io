# ABP App Settings

<web-summary>從執行中的程序往回找：DbMigrator 需取得要遷移的資料庫設定，AuthServer 提供登入流程，HttpApi.Host 與 Web 則各有自己的組態來源。</web-summary>

更新日期：2026-12-01

## 同一份設定改了，為什麼只有部分服務生效？

從執行中的程序往回找：DbMigrator 需取得要遷移的資料庫設定，AuthServer 提供登入流程，HttpApi.Host 與 Web 則各有自己的組態來源。只修改其中一個啟動專案，不會自動套用到其他程序。

先核對執行環境及設定鍵是否存在，再確認環境變數是否覆寫設定檔。排查時可以記錄設定鍵和來源，不必輸出連線字串或其他私密值。 [官方參考：ASP.NET Core 組態提供者](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/configuration/)

接續閱讀：[在開發環境管理敏感設定](aspnet-core-user-secrets-development.md)。


紀錄一下上版需要改的 AppSettings 設定檔。

例如：`appsettings.Production.json`

## DbMigrator

```json
{
  "ConnectionStrings": {
    "Default": "Server=tcp:Test-sqlserver.database.windows.net,1433;Initial Catalog=XXX;Persist Security Info=False;User ID=XXX;Password=XXX;MultipleActiveResultSets=False;Encrypt=True;TrustServerCertificate=False;Connection Timeout=30;"
  },
  "Redis": {
    "Configuration": "Test.redis.cache.windows.net:6380,password=XXX,ssl=True,abortConnect=False"
  },
  "OpenIddict": {
    "Applications": {
      "Test_Web": {
        "ClientSecret": "XXX",
        "RootUrl": "https://Web.azurewebsites.net"
      },
      "Test_Swagger": {
        "RootUrl": "https://Swagger.azurewebsites.net"
      }
    }
  }
}
```

## AuthServer

```json
{
  "App": {
    "SelfUrl": "https://Auth.azurewebsites.net",
    "CorsOrigins": "https://Swagger.azurewebsites.net",
    "RedirectAllowedUrls": "https://Swagger.azurewebsites.net,https://Web.azurewebsites.net"
  },
  "ConnectionStrings": {
    "Default": "Server=tcp:Test-sqlserver.database.windows.net,1433;Initial Catalog=Test;Persist Security Info=False;User ID=XXX;Password=XXX;MultipleActiveResultSets=False;Encrypt=True;TrustServerCertificate=False;Connection Timeout=30;"
  },
  "Redis": {
    "Configuration": "Test.redis.cache.windows.net:6380,password=XXX,ssl=True,abortConnect=False"
  }
}
```

## HttpApi.Host

```json
{
  "App": {
    "SelfUrl": "https://Swagger.azurewebsites.net",
    "CorsOrigins": "https://Angular.azurewebsites.net"
  },
  "ConnectionStrings": {
    "Default": "Server=tcp:Test-sqlserver.database.windows.net,1433;Initial Catalog=Test;Persist Security Info=False;User ID=XXX;Password=XXX;MultipleActiveResultSets=False;Encrypt=True;TrustServerCertificate=False;Connection Timeout=30;"
  },
  "Redis": {
    "Configuration": "Test.redis.cache.windows.net:6380,password=XXX,ssl=True,abortConnect=False"
  },
  "AuthServer": {
    "Authority": "https://Auth.azurewebsites.net",
    "MetaAddress": "https://Auth.azurewebsites.net"
  }
}
```

## Web

```json
{
  "App": {
    "SelfUrl": "https://Web.azurewebsites.net"
  },
  "RemoteServices": {
    "Default": {
      "BaseUrl": "https://Swagger.azurewebsites.net/"
    },
    "AbpAccountPublic": {
      "BaseUrl": "https://Auth.azurewebsites.net/"
    }
  },
  "Redis": {
    "Configuration": "Test.redis.cache.windows.net:6380,password=XXX,ssl=True,abortConnect=False"
  },
  "AuthServer": {
    "Authority": "https://Auth.azurewebsites.net"
  }
}
```

## 備註

[Azure Redis SSL 問題](Azure-Cache-for-Redis.md)
