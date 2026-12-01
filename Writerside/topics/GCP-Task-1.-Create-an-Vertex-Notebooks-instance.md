# GCP Task 1. Create an Vertex Notebooks instance

> 首次發表：2023-08-24

2023 年做 Vertex AI Challenge Lab 時，我先選了當時標示為預覽版的執行個體，建立畫面一直停在載入中。回頭對照課程，才發現它指定的是當時的「使用者管理筆記本」。重看這份舊實驗時，最值得先確認的是環境版本與區域，否則還沒開始寫模型，就會卡在建立機器這一步。

## 當時的環境 {id="lab-environment"}

我的筆記記下 TensorFlow 2.11、Python 3.10 與機型 `e2-standard-4`。區域和可用區取自該次課程發給學員的設定。這些條件只對應 2023 年的題目；今天重做時，先查當期實驗支援的映像，再選機型。若改用 GPU，估價時要把加速器與磁碟一起算進去。

建立完成的檢查點是能開啟該執行個體的 JupyterLab，並從 Notebook 得知目前使用的 Python 核心。接著才進入[下載練習筆記本](GCP-Task-2.-Download-the-challenge-notebook.md)。這篇沒有重新建立付費的雲端資源。

[Google Cloud Workbench 說明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction) · [原實驗](https://www.cloudskillsboost.google/focuses/22019?parent=catalog) · [舊筆記參考的 SageMaker 文章，梁宇輝](https://aws.amazon.com/cn/blogs/china/on-amazon-sagemaker-from-the-perspective-of-software-philosophy/)
