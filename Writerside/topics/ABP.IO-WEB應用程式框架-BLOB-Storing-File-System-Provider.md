# ABP.IO BLOB Storing File System Provider

> 首次發表：2023-01-13

選用檔案系統提供者時，應用服務讀寫的是 Blob 名稱，Host 才決定實體儲存位置。只把介面套件裝到應用層，還不足以讓正式 Host 寫入檔案。

### BLOB Storing

參考文檔：[BLOB Storing](https://docs.abp.io/zh-Hans/abp/latest/Blob-Storing)

首先安裝 [Volo.Abp.BlobStoring](https://www.nuget.org/packages/Volo.Abp.BlobStoring) 到 Domain

dotnet add package [Volo.Abp.BlobStoring](https://www.nuget.org/packages/Volo.Abp.BlobStoring)

並添加依賴到模組

DomainModule

`Volo.Abp.BlobStoring[DependsOn(typeof(AbpBlobStoringModule))]`

即可使用 `IBlobContainer` 來寫入或讀取檔案 (實際上還不行)

```
using System.Threading.Tasks;
using Volo.Abp.BlobStoring;
using Volo.Abp.DependencyInjection;

namespace AbpDemo
;

public class MyService : ITransientDependency
{
  private readonly IBlobContainer _blobContainer;

  public MyService(IBlobContainer blobContainer)
  {
    _blobContainer = blobContainer;
  }

  public async Task SaveBytesAsync(byte[] bytes)
  {
    await _blobContainer.SaveAsync("my-blob-1", bytes);
  }

  public async Task<byte[]> GetBytesAsync()
  {
    return await _blobContainer.GetAllBytesOrNullAsync("my-blob-1");
  }
}

```

### BLOB Storing Provider

參考文件：[BLOB Storing Provider](https://docs.abp.io/en/abp/latest/Blob-Storing-File-System)

然後安裝存儲提供者到 Host 專案，這裡以檔案系統為例

dotnet add package [Volo.Abp.BlobStoring.FileSystem](https://www.nuget.org/packages/Volo.Abp.BlobStoring.FileSystem)

HostModule

`[DependsOn(typeof(AbpBlobStoringFileSystemModule))]`

並進行服務註冊與設定

```
Configure<AbpBlobStoringOptions>(options =>
{
    options.Containers.ConfigureDefault(container =>
    {
        container.UseFileSystem(fileSystem =>
        {
            fileSystem.BasePath = "C:\\my-files";
        });
    });
});
```

### Testing

測試時需要再把 Provider 裝到測試專案並再設定一次

TestBaseModule

`[DependsOn(typeof(AbpBlobStoringFileSystemModule))]`

然後就可以寫測試並執行應該會看到檔案在指定位置

### 備註

儲存路徑如果以反斜線 / 開頭，會跑到磁碟槽跟目錄

### 參照

[Blob Storing | Documentation Center | ABP.IO](https://docs.abp.io/en/abp/latest/Blob-Storing)

[Blob Storing File System | Documentation Center | ABP.IO](https://docs.abp.io/en/abp/latest/Blob-Storing-File-System)

[EasyAbp/FileManagement](https://github.com/EasyAbp/FileManagement)

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/6.0.0/docs/zh-Hans/Blob-Storing.md)
