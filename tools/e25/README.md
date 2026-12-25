# v580 起加新資料的工具（假設 repo 在 /home/claude/mm）
1. 先抓 rAthena：把 db/re 的 item_db_equip、item_combos、item_enchant、mob_db、item_db_etc 五個 yml 從 raw.githubusercontent.com 存到 /home/claude/ra/。
2. `lib.py`：`eq()` 做裝備、`conv()` 把 rAthena 腳本轉成效果程式、`combos()`＋`autod()` 找套裝並寫說明、`mob()` 做魔物。
3. `twp.py`：`parse(台版說明, 查不懂的清單)` 把台版中文說明轉成效果程式；查不懂的一定要自己補。寫法看 `example_b4.py`（第 4 批的實際腳本）。
4. 產出 JSON 後用 `add.py 檔案.json` 併進 data/db10.js。
5. 測試：`gt.py 檔案.js`（在遊戲裡跑程式）、`testb.js`（TESTK 換成新裝備清單）、`wear.py 職業 "裝備,裝備;裝備"`、`tabs.py`（點過全部分頁）、`save.py`（舊存檔；先把上一版解到 /home/claude/old）。
6. 發布：`rel.py v584 "說明" 更新紀錄.json`，會同步小百科、寫紀錄、蓋章、推送，並把 Claude 版的 index.html 放到 /home/claude/art/。
E25 的欄位：items eq cj combo tk qr dr mobs raw maps dun xen 同 E24；box 箱子內容、gift 副本獎勵、mapadd 地圖加魔物、xadd 附魔師加裝備、roi 附加能力道具、tune 改造、runew 符文收集獎勵、nm 改名、dsc 補說明。
