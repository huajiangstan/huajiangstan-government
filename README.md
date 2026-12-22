# 華江斯坦政府資訊網 / Government Information Website of Huajiangstan
**v0.3.0** — 國家資料校訂、行政區詳情與皇宮專區

## 從 v0.2.0 更新
1. 將 v0.3.0 更新 ZIP 解壓至空資料夾。
2. 保留既有網站所有檔案，將更新包中的檔案及資料夾合併至儲存庫根目錄，覆寫同名檔案。不要刪除原本的 assets/images。
3. GitHub Code → Add file → Upload files，提交更新包解壓後的內容（保留資料夾層級），提交訊息 `Release v0.3.0`。
4. 等待 GitHub Pages 自動部署，不必重新調整 Pages 設定。確認新頁面可用。
5. 若要本機預覽，先把更新包合併到完整 v0.2.0 網站，再開啟 index.html。

## 本機預覽（不用安裝軟體）
1. 解壓 ZIP。
2. 開啟解壓後的 `index.html`。請勿單獨移動 HTML 檔：assets、pages 等目錄須保留。
3. 點選各專區、搜尋圖示及新聞分類；縮窄瀏覽器視窗查看手機布局。
4. 網頁已由 build.py 生成，不需要 Python、Node.js 或伺服器才能瀏覽。

## 第一次部署 GitHub Pages
1. 登入 GitHub，建立新的公開儲存庫 `huajiangstan-government`（不要使用國家圖書館的儲存庫）。
2. 在 Code 頁面選擇上傳檔案，將解壓後的**內容**（index.html、assets、pages、data、build.py 等）放到儲存庫根目錄，不要把它們再包在額外的一層資料夾，也不要上傳 ZIP 本身。保留原有目錄層級。若透過瀏覽器上傳不便，可用 GitHub Desktop。
3. 提交變更到 main 分支，確認 Code 頁面根目錄可以看到 index.html。
4. Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: main → / (root) → Save。
5. 等待部署成功，使用該頁提供的網址。一般專案網址形如 https://你的帳號.github.io/huajiangstan-government/。
6. 確認 GitHub Pages 可訪問再更新舊官網連結。初版請先獨立試運作，不必立即關閉舊站。

官方說明：https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

## 資料管理
- data/site.json：名稱、標語、國家基本資訊、社群連結、主視覺（首頁目前顯示 hero 陣列的第一張；輪播控制預留到後續版本）。
- data/news.json：新聞標題、中英文摘要、日期、分類、原文或既有紀錄網址。sourceType 設為 original 時標註原始公告；record 表示舊站紀錄。
- data/institutions.json：國家資源的正式名稱、中英文介紹、網址（null 代表未取得）。
- data/country.json：國家基本資訊、象徵、歷史事件與現行一級行政區；歷史與行政區英文名稱及部分細節待校訂。
- data/sections.json：各導覽分區及對應舊站連結。
- 修改上述 JSON 後，在本機有 Python 3 時執行 `python build.py`（Windows 亦可用 `py build.py`），會重新生成 index.html、pages/*.html、assets/js/search-data.js。重新上傳生成結果及資料檔。
- assets/css/main.css：全站版面與配色；assets/js/main.js：選單、搜尋、分類。
- assets/images：使用者原始國徽、國旗、橫幅。網站不修改這三個檔案的位元內容。
- 字體採用本機可用的思源字體/系統字體；沒有額外依賴外部字體或 CDN。

## 目前狀態
- 已建立17個頁面，包含國家概況、國家象徵、歷史、行政區總覽、六個行政區詳情及皇宮。政府、外交、公共服務仍沿用初版入口。
- 國旗、國徽、年表、州旗及現有州徽提供下載；國歌及行政區劃地圖連結原官網，皇室頌歌連結原嵌入影片。
- 新聞區暫列兩筆舊官網已核對的事件記錄，以事件日期排列；非正式新聞稿發布日期。待提供正式新聞原文後替換或增補。
- 國家圖書館已連結正式網站；柳京科學院尚未設置網站，電訊報網址待確認，未設假連結。公眾假期正式資料亦待補。
- 國籍、外交申請沿用舊站相關部會入口，本站不收集個資。
- 使用靜態文件檢查，v0.3.0 尚未完成真實瀏覽器與 GitHub Pages 上線驗收（本地 Chromium 執行檔缺失）。

## v0.3.0 資料維護
- country.json：國家資料、官方年表、六個行政區及下級區劃，country.py 生成各詳細頁。
- royal.json：皇室人物、頭銜及在位時期；royal.py 生成皇宮頁面。
- assets/images/divisions：旗徽素材；原始州徽另存，網站顯示去背版本。
- 尚未有正式英譯之地名採暫譯；華江尼西亞州另一堡名稱待確認。
- 新聞預留日後的 API/RSS 同步與人工維護；公共服務留待獨立一站式系統串接。
