# GCP Task 3. Build and train your model locally in a Vertex notebook

> 首次發表：2023-09-05

下載練習檔後，我在筆記本找不到教學指定的 `#TODO`。實際的註解在井字號後面留了空格，搜尋 `TODO` 就能定位到要補的儲存格。先依序執行前面的設定與資料準備，才能在同一個核心裡使用已經載入的物件。

這一格負責文字前處理。先拿一小筆句子檢查前處理層的輸出，再把結果交給 BERT 編碼器；如此可以區分資料形狀或型別問題與模型訓練問題。舊筆記沒有保留完整一輪的訓練指標。

![※ 這邊要搜尋 # TODO 而不是 #TODO 否則會找不到正確位置 (我這邊是找 TODO)](dotblogs-c999bdd2-1693901944.jpg)

[TensorFlow 的 BERT 文字分類示例](https://www.tensorflow.org/text/tutorials/classify_text_with_bert) · [原實驗](https://www.cloudskillsboost.google/focuses/22019?parent=catalog)
