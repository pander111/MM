# 仙境放置小黑窗

RO 風格的放置文字遊戲。打開 https://pander111.github.io/MM/ 就能玩。

小百科（道具、裝備、卡片、影子裝備、怪物、地圖、附魔說明）：https://pander111.github.io/MM/wiki/

這個版本存檔存在瀏覽器裡，換裝置請用遊戲內的離線碼搬存檔；組隊、公會、聊天、交易所等多人功能只在 Claude 版可用。

## 檔案結構（v541 起）

- `index.html`：只放畫面、樣式和遊戲邏輯（框架）。
- `data/db1.js` ～ `data/db10.js`：遊戲資料庫（道具、怪物、地圖、技能、卡片效果、圖片等純資料），由原本 index.html 裡的大型資料常數原封不動搬出來。
- 載入順序：`index.html` 先依序載入 `data/db1.js` → `db10.js`（一般 `<script src>`，照順序執行），接著一段檢查程式確認資料都到齊，最後才跑主程式。主程式裡原本 `const GD={...}` 這類寫法改成 `const GD=__RD.GD`，拿到的是同一份資料，邏輯沒有改。
- 資料少一份（網路斷掉）時畫面會出現紅色提示，主程式不會繼續跑，也不會蓋掉存檔。
- 改資料：直接改 `data/` 裡對應的 `__RD.名稱=...` 那一行。
- 部署前執行 `python3 tools/stamp.py`（v558 起）：`RO_BUILD`、`version.json` 換成現在時間；`data/dbN.js?v=` 換成該檔內容的雜湊。沒改到的資料檔網址不變，玩家瀏覽器直接用快取，不會每次更新都重新下載 6MB（省流量）。不要再用把所有 `?v=` 都換成時間的舊做法。
- Claude 版（artifact）要連 `data/` 裡的檔案一起上傳。
- 小百科同步（v577 起）：遊戲資料有動到，先跑 `python3 tools/wiki.py`（用瀏覽器讀遊戲實際資料，重做 `wiki/db.json`，含取得方式），再寫更新紀錄、跑 `tools/stamp.py`。加 `--dry` 只輸出到 /tmp 不寫檔。
- `data/db8.js` 的 `__RD.C577`：v577 補上的官方套裝。
- `data/db8.js` 的 `__RD.E23`：v578 的卡片、魔物、裝備、套裝（index.html 會併進 E22 一起掛上）。
- `data/db9.js` 的 `__RD.E24`：v579 的 CH1、零號細胞、改造（tune）、符文石碑（rune）、隨機能力（ero）、副本 dw1～dw5（index.html 會併進 E22 一起掛上）。
- `data/db10.js` 的 `__RD.E25`：v580 起的新資料（符文獎勵、幻影、拉比昂、披肩盾牌…），之後的批次也加在這裡；index.html 會併進 E22 一起掛上。加資料的工具和做法看 `tools/e25/README.md`。
