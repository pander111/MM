# v580 起加新資料的工具（假設 repo 在 /home/claude/mm）
1. 先抓 rAthena：把 db/re 的 item_db_equip、item_combos、item_enchant、mob_db、item_db_etc 五個 yml 從 raw.githubusercontent.com 存到 /home/claude/ra/。
2. `lib.py`：`eq()` 做裝備、`conv()` 把 rAthena 腳本轉成效果程式、`combos()`＋`autod()` 找套裝並寫說明、`mob()` 做魔物。
3. `twp.py`：`parse(台版說明, 查不懂的清單)` 把台版中文說明轉成效果程式；查不懂的一定要自己補。寫法看 `example_b4.py`（第 4 批的實際腳本）。
4. 產出 JSON 後用 `add.py 檔案.json` 併進 data/db10.js。
5. 測試：`gt.py 檔案.js`（在遊戲裡跑程式）、`testb.js`（TESTK 換成新裝備清單）、`wear.py 職業 "裝備,裝備;裝備"`、`tabs.py`（點過全部分頁）、`save.py`（舊存檔；先把上一版解到 /home/claude/old）。
6. 發布：`rel.py v584 "說明" 更新紀錄.json`，會同步小百科、寫紀錄、蓋章、推送，並把 Claude 版的 index.html 放到 /home/claude/art/。
E25 的欄位：items eq cj combo tk qr dr mobs raw maps dun xen 同 E24；box 箱子內容、gift 副本獎勵、mapadd 地圖加魔物、xadd 附魔師加裝備、roi 附加能力道具、tune 改造、runew 符文收集獎勵、nm 改名、dsc 補說明。

# v584 起：台版原文資料庫（約 10 分鐘可以重建，不用一件一件查）
1. `mkdir -p /home/claude/web/{bh,nt,en}`；`src_bh.py` 下載巴哈「解檔」系列文（2018～現在，每件道具都有 ID 和台版說明），`python3 -I txt.py /home/claude/web/bh/4*.html` 轉文字，`src_mk.py` 做成 `/home/claude/web/tw.json`（約 5800 件）。查法：`tw.py -f 道具名稱或ID`。
2. 官網可以直接 curl。改造頁 id=205519 存成 web/tune.html → txt.py → web/tune.txt（LT 裝備全部能力＋材料）；英雄武器-LT 能力在 id=215581；附魔說明 216543 裡的連結存到 web/en/；掉落公告 id=216719；`ns.py 關鍵字` 是官網公告全文搜尋，`src_gnjoy.py` 整批抓。
3. rAthena 裡 AegisName 有 `_TW` 的是台服專用，效果可以直接用。幻想廳要真人驗證，ragnaplace 只能一頁一頁讀，最後才用。
4. `offi.py`：`parse(多行台版說明, 部位)` → 效果程式＋套裝＋看不懂的句子（unk 有數字的一定要處理）。`xenp.py`：官網附魔公告 → xen.x（含升階、指定、重置）。用法看 `b5.py`（裝備）、`b5b.py`（組合）、`b5c.py`（附魔、附加能力、符文）。
5. E25.relic：副本通關寶箱 {副本代碼:{n,L:[[道具,%,精煉]]}}；E25.loc：頭具位置 m 頭中、l 頭下。

# v585 補充（第 6 批：b6.py → b6b.py → b6c.py，index.html 改動在 b6i.py）
1. `abon`（機率觸發的暫時增益）的種類只有 `hit`＝攻擊時、`mag`＝魔法攻擊時、`hurt`＝被打時、`sk:技能代碼`＝使用技能時。寫成 `atk` 不會發動。單一技能的變動詠唱百分比用 `bVariableCastrate`（兩個參數），`bSkillVariableCast` 是毫秒。
2. 新的查法：**仙境全書 ro.ntome.com 可以直接 curl**（/item/armour/headtop.html、/item/weapon/bow.html、/item/enchant/misc.html…，整頁就是整類的台版說明，txt.py 可以轉）；**幻想廳用 WebFetch 讀得到**（https://rd.fharr.com/item-道具ID.html、/db/search/?nameString=關鍵字），shell 不要用。官網活動頁 event.gnjoy.com.tw 也能 curl。官網公告有些是圖片，在巴哈攻略文裡找得到同一張圖（upload.gnjoy.com.tw），下載後直接看。
3. E25 新欄位：npc 附魔師說明；enfix 附魔改名／修正；xen 的 pk.c＝每個選項自己的 [材料,Zeny]、pk.f／sf＝失敗裝備沒事的成功率；dsc 搭配 cj 可以整個換掉說明；tune 的 dr 可以是正數。附魔效果裡用 isEq(["裝備"]) 判斷搭配裝備，combo 的 i 也可以放附魔代碼。
4. have() 和 /tmp/en.json（全部附魔的 {代碼:名稱}，用 gt.py 倒出 EN_ST）要先有，b6.py 才能跑。

# v586 補充（第 7 批：b7.py；index.html 只改了 roRoll 和能力池那一行）
1. **官網「機率」公告抓得到完整表格**：`prob.py 道具名稱…` 會搜尋機率公告（news_catalog_id=8）、讀 data-include-page 的代號，再 POST /Notice/forAjax_ScrollSubInfo2 拿到每項能力和機率，存成 web/prob.json。舊公告（Scroll/index.html）用沒有 2 的那支。官網表格偶爾有打錯字（例：MATK+1~0），在 b7.py 的 FIX 修正。
2. E25.rog＝官方能力池（O_道具代碼：每一欄一條，每項 [代碼,最小,最大,機率%]）；E25.roc＝新的隨機能力代碼（110～156，下次從 157 開始）。只有一欄的道具只附加 1 條。
3. 還是暫定的附加能力：血腥之血、白銀／黃金天使像、薩克萊四種、兩本研究錄秘笈（官網沒有機率公告；研究錄秘笈在官方其實是製作研究錄的配方，不是附加能力道具）。
4. 仙境全書 /instance.html 有台版全部副本的等級、冷卻和官方介紹頁連結；/item/armour/headbot.html 是頭下。
5. 還沒做、已經找到資料：超高頻物理／魔法／強運推進翼（仙境全書披肩頁，搭配戰鬥核心處理器、深藍太陽眼鏡、凱旋之耳）、封印王卡卡冊（41 種封印卡片，官網 215707 有機率）、戰死者之墓王卡卡冊（219694）。
6. b7.py 不能重跑兩次，重跑前要把 data/db10.js 還原成上一版。
