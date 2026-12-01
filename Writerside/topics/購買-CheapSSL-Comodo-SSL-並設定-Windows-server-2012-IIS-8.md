# CheapSSL Comodo SSL 設定

> 首次發表：2020-12-26

---

維護 IIS 舊站時，我會先列出使用者真正連線的主機名稱，再核對申請的憑證和 IIS 站台繫結。付費方式、驗證郵件與操作畫面是 2020 年的紀錄。本次依文件核對，未在 Windows Server 2012 重作申請。

## SSL 驗證級別 {id="ssl-validation-levels"}

購證時可以分開看兩件事：簽發機構驗證了誰，以及憑證涵蓋哪些名稱。DV 著重網域控制權，OV 和 EV 另有組織身分的查核。Chrome 自第 77 版便將 EV 資訊移到頁面資訊中；驗收時要看實際收到的憑證，網址列顏色無法作為通用判準。 [Chromium 的 EV 介面變更紀錄](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/security/ev-to-page-info.md)

## SSL 憑證種類 {id="ssl-certificate-types"}

假設服務同時使用 `example.org`、`www.example.org` 和 `api.dev.example.org`，申請前應逐一列入需求。比對簽發結果時看 Subject Alternative Name。一個 `*.example.org` 通常能涵蓋同一層的 `www.example.org`，根網域及多一層的 `api.dev.example.org` 則需要另外涵蓋。原文購證參考來自 [Cootag 的舊文](https://cootag.com/Topic/51621-Buy-Cheap-SSL.html)。

完成 IIS 繫結後，從另一台用戶端依實際主機名稱開啟站台，核對憑證名稱、有效期與簽發鏈。多個站台共用連接埠時，還要確認用戶端取得了預期站台的那張憑證。 [Microsoft 的 IIS HTTPS 繫結說明](https://learn.microsoft.com/en-us/iis/manage/configuring-security/how-to-set-up-ssl-on-iis)

## SSL 設定範例 - Windows Server 2012 IIS 8 {id="ssl-setup-example"}

- 環境：Windows server 2012 IIS 8
- 憑證：單一憑證
- 網域：不同主網域

### 設定流程

1. 建立憑證要求
   Windows Server 2012 => IIS 8 => 服務器證書 => 創建證書申請
   ![Windows Server 2012 = IIS 8 = 服務器證書 = 創建證書申請](dotblogs-9f823204-1608988876.jpg)![Windows Server 2012 = IIS 8 = 服務器證書 = 創建證書申請 2](dotblogs-9f823204-1608988886.jpg)![Windows Server 2012 = IIS 8 = 服務器證書 = 創建證書申請 3](dotblogs-9f823204-1608991145.jpg)![Windows Server 2012 = IIS 8 = 服務器證書 = 創建證書申請 4](dotblogs-9f823204-1608988902.jpg)![Windows Server 2012 = IIS 8 = 服務器證書 = 創建證書申請 5](dotblogs-9f823204-1608988909.jpg)![Windows Server 2012 = IIS 8 = 服務器證書 = 創建證書申請 6](dotblogs-9f823204-1608988916.jpg)做到這步要先到網頁購買並建立憑證，建立過程會需要將以上文字檔內容貼到InputCsr欄位。​
2. 購買憑證
   購買網址：<https://cheapsslsecurity.com/comodo/positivessl.html>
   依需求數量購買並完成線上刷卡結帳
3. 建立憑證
   於訂單頁面點擊 Generate Cert 開始建立憑證
   訂單網址：<https://cheapsslsecurity.com/client/ordersummary.html>
   ![訂單網址頁面](dotblogs-9f823204-1608986491.jpg)![訂單網址頁面 2](dotblogs-9f823204-1608986497.jpg)![訂單網址頁面 3](dotblogs-9f823204-1608986507.jpg)做到這步需要把IIS產生的文字檔內容複製貼上到中間InputCsr欄位
   ![InputCsr 欄位](dotblogs-9f823204-1608989085.jpg)接續上一步驟，點完繼續之後會看到以下畫面，請點擊 Download Auth File 按鈕下載驗證檔案到目標站台目錄  /.well-known/pki-validation/
   ![Download Auth File 按鈕](dotblogs-9f823204-1608990910.jpg)![Download Auth File 按鈕 2](dotblogs-9f823204-1608991529.jpg)如果剛剛還沒下載驗證檔案，可以在這裡點擊 Download Auth File 按鈕下載到目標站台目錄  /.well-known/pki-validation/
4. 驗證網址
   這邊需要到dns將domain指到目標網站Server的IP並於IIS繫結domain到目標站台​，
   並於該站台根目錄建立 /.well-known/pki-validation/ 資料夾目錄結構
   放入上面下載的驗證檔案 validation-file.txt

   ※ 但是Windows目錄不能包含小點點 .
   所以這邊用 添加虛擬目錄 的方式建立對應目錄結構
   ![所以這邊用 添加虛擬目錄 的方式建立對應目錄結構](dotblogs-9f823204-1608990221.jpg)![所以這邊用 添加虛擬目錄 的方式建立對應目錄結構 2](dotblogs-9f823204-1608989944.jpg)![所以這邊用 添加虛擬目錄 的方式建立對應目錄結構 3](dotblogs-9f823204-1608990206.jpg)
   確保輸入網址 **http://example.com/.well-known/pki-validation/validation-file.txt**
   可以看到該檔案的內容
   ![可以看到該檔案的內容](dotblogs-9f823204-1608990303.jpg)到這邊即驗證完URL所有權
5. 完成證書申請
   訂單網址：<https://cheapsslsecurity.com/client/ordersummary.html>
   ![訂單網址頁面](dotblogs-9f823204-1608991862.jpg)進去之後下載憑證檔案
   ![下載憑證檔案](dotblogs-9f823204-1608992232.jpg)下載並解壓縮之後到 Windows Server 2012 => IIS 8 => 服務器證書 => 完成證書申請
   ![完成證書申請](dotblogs-9f823204-1608992688.jpg)![完成證書申請 2](dotblogs-9f823204-1608992765.jpg)到這就完成了SSL
6. 繫結到網站 https

   ※ 需要服務器名稱指示 千萬記得勾選！
   ![※ 需要服務器名稱指示 千萬記得勾選！](dotblogs-9f823204-1608993181.jpg)

   ## ※ 需要服務器名稱指示 千萬記得勾選

- 如果忘記勾，其他網站的憑證可能都會被改成這個，請到其他有綁ssl的網站確認憑證是否正確，有誤請換回正確的憑證並將「需要服務器名稱指示」打勾！

## **到此完成一個網站的一個domain https ssl 憑證申請與綁定！**

**P.S. Windows Server 2008 一個IP只能綁一個domain的https !!!**

參照：[6個步驟完成 CheapSSL 購買 Comodo SSL 憑證及安裝設定](https://cootag.com/Topic/51621-Buy-Cheap-SSL.html)
參照：[How to Install a Certificate](https://knowledge.cheapsslsecurity.com/support/solutions/articles/22000202334-microsoft-iis-8)
