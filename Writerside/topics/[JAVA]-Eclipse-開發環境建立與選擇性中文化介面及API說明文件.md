# [JAVA] Eclipse 開發環境建立與選擇性中文化介面及API說明文件

<web-summary>整理舊版 Eclipse 的三項語言設定：Java 執行環境、Babel 介面翻譯和 Javadoc 附加文件。</web-summary>

> 首次發表：2011-07-12

這篇原先記錄 2011 年的 Eclipse 3.5 與 JDK 6。重建同年代的 Java 工作環境時，先分清楚要解決的是 IDE 顯示語言，還是按下說明後看不到對應版本的 Java API。這兩件事走不同的設定。

- **介面選單。** Eclipse 的 Babel 專案提供語言套件。先記下目前安裝的 Eclipse release，再找對應版本的語言包；缺少翻譯的項目仍可能顯示英文。
- **Java API 文件。** 找出專案實際採用的 JDK 版本，再為對應程式庫指定該版的 Javadoc。切換選單語言不會改變 JDK 或第三方套件的文件來源。
- **檢查結果。** 重新開啟 IDE 看選單是否切換，再從專案內一個標準函式庫類別打開 Javadoc，核對類別與版本。二者可分開驗證。

舊筆記參考過老魚針對 Eclipse 3.4 與 3.5 的安裝紀錄。當年的套件與非官方中文文件屬歷史資料，本次未重建該環境。

[Eclipse Babel](https://projects.eclipse.org/projects/technology.babel) · [老魚的 Eclipse 3.4 筆記](https://oss-tw.blogspot.com/2008/12/eclipse-34-ide-jdk-api.html) · [Eclipse 3.5 中文化筆記](https://oss-tw.blogspot.com/2009/07/eclipse-35babel.html)
