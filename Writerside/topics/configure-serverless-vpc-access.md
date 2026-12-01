# 讓 Cloud Run 連到 VPC 內的服務

當容器要呼叫只有內部位址的服務，先找出目的端所在的 VPC、子網與連接埠，再確認 Cloud Run 修訂版本的輸出流量設定。能透過公開網址叫用 Cloud Run，只驗證了對外提供服務的入口。

Cloud Run 可以使用 Direct VPC egress，或經由 Serverless VPC Access 連接器送出流量。維護舊服務時可先在該修訂版本查看使用哪種方式，並記下選用的網路與流量範圍。目的名稱解析、路由與目的端的防火牆規則都會影響連線，排查時應分項確認。

以預期的服務身分呼叫一個已知的唯讀端點，對照用戶端結果與目的服務的存取紀錄。這裡依 Google 文件整理，本次未在雲端建立資源。 [Google Cloud 的兩種 VPC 連線方式](https://docs.cloud.google.com/run/docs/configuring/connecting-vpc)
