# 華江斯坦政府資訊網 / Government Information Website of Huajiangstan
**v0.7.0** — 聯絡專區及網站更新資訊

## 從 v0.6.0 更新
本次為增量更新，請保留 v0.6.0 所有檔案，將更新包內容覆寫同名檔案。無需刪除任何檔案，更新檔案少於100，可一次上傳。提交訊息 `Release v0.7.0`。
在本機驗收時，必須先將更新包合併至完整 v0.6.0 網站，再開啟 index.html。

## 本機預覽（不用安裝軟體）
1. 解壓 ZIP。
2. 開啟解壓後的 `index.html`。請勿單獨移動 HTML 檔：assets、pages 等目錄須保留。
3. 點選各專區、搜尋圖示及官方社群連結；縮窄瀏覽器視窗查看手機布局。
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
- data/news.json：停用並清空；歷史資料保留於 v0.5.1 備份，生成器不再讀取。
- data/institutions.json：國家資源的正式名稱、中英文介紹、網址（null 代表未取得）。
- data/country.json：國家基本資訊、象徵、歷史事件與現行一級行政區；歷史與行政區英文名稱及部分細節待校訂。
- data/sections.json：各導覽分區及對應舊站連結。
- 修改上述 JSON 後，在本機有 Python 3 時執行 `python build.py`（Windows 亦可用 `py build.py`），會重新生成 index.html、pages/*.html、assets/js/search-data.js。重新上傳生成結果及資料檔。
- assets/css/main.css：全站版面與配色；assets/js/main.js：選單、搜尋、分類。
- assets/images：使用者原始國徽、國旗、橫幅。網站不修改這三個檔案的位元內容。
- 字體採用本機可用的思源字體/系統字體；沒有額外依賴外部字體或 CDN。

## v0.4.0 資料維護
- government.json：憲政架構、統治會議、原編制內閣、官員肖像與尊稱、六個一級行政機關；government.py 生成政府頁面。
- country.json：歷史事件、行政區及國家資料；country.py 生成各詳細頁。
- royal.json：皇室成員及歷任最高統治者；royal.py 生成皇宮頁面。
- 國歌與皇室頌歌點擊後載入 YouTube 嵌入播放器，另附外部連結。
- 電訊報已連結 Facebook；新聞同步 API/RSS 已取消，公共服務一站式系統留待後續開發。
- 選舉委員會為非常時機關，暫不對外顯示。內閣使用十二月十四日改組前的原編制，非臨時改組名單。
- 部分尚未正式確認的英文職掌及地名採暫譯。
- 檢查：執行 python validate.py；若安裝好 Playwright 與 Chromium，可執行 node test.mjs。此版本已完成靜態連結與內容檢查，但本機缺少 Chromium，實際瀏覽器及 YouTube 播放仍待上線驗收。

## v0.5.0 資料維護
- data/diplomacy.json：100筆外交與組織名錄、188筆外交沿革（含最新使用者提供的修正）、16筆駐外機構，原圖存放 assets/images/diplomacy。
- diplomacy.py 生成 foreign.html 及 missions.html；資料、國旗、簡稱、正式國名與沿革一併進入搜尋索引。
- 名錄以舊站2026-10-18版本與使用者提供截至2026-12-23的更正為準；81筆有效邦交、9筆有效代表處關係、2筆承認、5筆凍結/中止/斷交，另3個國際組織。此為匯入名錄統計，而非另行調查的國家總數。
- 駐外機構根據2026-12-16微國家百科名錄：5個總大使館、8個大使館、3個代表處；代表團不發布。外交沿革和駐外機構來源日期不同，個別設館沿革有差異，未擅自合併。
- 波比王國、郲夏帝國保留簡稱，展開顯示正式中文國名；索菲亞社會主義聯邦共和國保留可搜尋名稱。部分英文僅沿用原站或暫譯。
- 外交事務表單使用新網址；政策白皮書連到原 Google Drive 文件；國際條約由國家圖書館收錄。無封禁欄目、三個旅遊警示均無；國際總會已退出，聯合微國家組織列觀察員。
- 檢查：python validate.py，node test-diplomacy.mjs（離線互動邏輯模擬），node test.mjs（需 Playwright、Chromium）。實際 Chromium 瀏覽器測試因執行檔缺失未完成。

## v0.5.1 修正
- 凍結仍屬原關係等級：奧沃特聯邦帝國回到邦交國；津輕黑石聯盟回到代表處關係。凍結標籤保留。
- 斷交分類獨立：當前名錄82筆邦交、10筆代表處、2筆承認，歷史斷交35筆（百科32筆加12月後續更正3筆），3個國際組織。
- 歷史名錄來源為2026-12-09百科固定版本（data/diplomacy.json relationsSource）。32面歷史國旗均依使用者提供的百科素材與表格逐筆配對，採小尺寸顯示（28面點陣縮圖及4面SVG）。英文名稱僅補入名詞標準化文件確認之9筆；其餘保留中文。歷史年份不詳者維持來源精度。斷交列表使用中文優先緊湊列式排版，展開可查已知英文名稱及歷史沿革。
- 自定義之箱會籍改為共同召集國；原標記中止外交關係者統一顯示已斷交。
- 132筆名錄、252筆外交沿革，256筆搜尋索引。靜態及離線互動驗證通過；未完成實際瀏覽器驗收。


## v0.6.0 修正
- 官網定位為輕量資訊門戶，首頁依序為主視覺、國家概況、服務快捷入口、國家資源、頁尾聯絡及社群。
- 主導覽五項，取消新聞公告專區、卡片、篩選及原新聞搜尋紀錄。舊 pages/news.html 僅保留無腳本的相容轉址，導向首頁官方社群區，避免增量更新後舊頁可用；不列入搜尋，也禁止索引。
- 官方社群五個（Facebook、Instagram、Threads、TikTok、Discord），電訊報兩個（Facebook、Instagram），分組列於全站頁尾，並加入全站搜尋。採用使用者本次提供的名單，舊 X 入口移除；Threads 去除分享追蹤參數。
- 不嵌入社群貼文，不新增 API、登入、後台、外部字體或框架。
- 未變更國家、皇室、政府、外交及公共服務內容。17個正式內容頁、1個相容轉址，260筆搜尋資料。
- 靜態連結、內容與外交互動模擬驗證通過。Chromium 執行檔缺失，未完成視覺驗收；社群網址按使用者提供設定，未測試外站登入、邀請或帳戶可用性。

## v0.7.0 修正
- 主導覽第六項為「聯絡我們」，桌面六等分，手機兩欄三列；官方社群、電訊報、電子郵件使用獨立按鈕。X / Twitter 暫為停用按鈕，不連至舊帳號。
- 頁尾保留聯絡我們入口、網站資訊與來訪地區統計；不重複陳列全部社群網址。合法的舊新聞網址導至聯絡頁官方社群。
- 每次執行 build.py 時自動取得 UTC+8 當下時間，輸出一致的 time datetime 到全部18個正式頁面。此時間為網站生成時間，不是訪客瀏覽時間；直接修改 GitHub 靜態 HTML 而不重建則不會更新。正常版本更新流程由生成器產出包含新時間的全站 HTML。
- 來訪地區統計預留第三方計數器。取得專屬計數器後，將 data/site.json 的 visitorCounter.imageUrl 與 visitorCounter.pageUrl 設為服務所提供的 HTTPS 圖片及統計頁網址，再執行 build.py；未設定時顯示尚未啟用，不對外發送統計請求、不編造數字。訪客地區為連線位置估計，並非國籍。啟用後由第三方接收訪客連線資訊；需先確認採用服務。
- 18個正式內容頁、1個轉址，261筆搜尋資料；其餘已驗收內容保持不變。靜態和離線互動驗證通過，瀏覽器執行檔仍不可用。
