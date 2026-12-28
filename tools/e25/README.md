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

# v587 補充（第 8 批：b8.py → b8i.py，都不能重跑兩次；b8i.py 會改 index.html 和各 data 檔的舊說明）
1. 跑 b8.py 前要有：`prob.py 亡者邪惡`（web/prob.json）、web/prob8.json（用 prob.py 的 tab('Sealed_Card') 存成 {"Sealed_Card":…}）、web/oi/card_*.txt（仙境全書 /item/card/{acc,body,cloak,helmet,shield,shoes,weapon}.html 轉文字）、/tmp/acc.json 和 ra/FridayDungeon.txt（rAthena npc/re/instances，可以附魔的飾品 ID 和機率表都在裡面）。
2. E25 新欄位：pack＝打開得到固定數量的包（PACKF）；bufi＝限時 BUFF 道具 {d 秒,e 效果}，彼此會互相蓋掉；dun 的 days＝開放日（0 是週日）、rnds＝每一輪的隨機王 [[ID,權重]]（st 用 boss:'w0'、'w1'…）、vr＝幻想叢書紀念品（通關另外給書籤、小卡、成長藥水）；xen 的 s.g＝先選能力系列再隨機 [{n,w}]；xpel 道具的 xv＝[200 等以下經驗,200 等以上經驗]。
3. 新查法：**幻想廳搜尋可以一次查一整類的 ID**（https://rd.fharr.com/db/search/?nameString=封印），道具頁有台版掉落率（https://rd.fharr.com/db/item/28483/）；魔物數值截圖在巴哈 436208 二樓；副本總整理在巴哈 436660。
4. 還是暫定的：次元武器掉落率（官網、幻想廳、巴哈都沒有數字，只確定是深層深淵魔物直接掉）；邪靈手套、巨神蟒蛇皮掉落率；新鮮玫瑰的沾血硬幣數量；秘笈的神秘咒語集數量；封印王卡卡冊的兌換券張數；幻想叢書 003、007、008、012 的魔物（官方沒公布，用相近的代替）。
5. 副本已經和仙境全書 /instance.html 對過。還沒有的只剩：與白䳸一起巡邏（EP19，200 等）、各章節的劇情副本、轉職和活動副本。等級和仙境全書不一樣的（遊戲／仙境全書）：章魚洞窟 90／70、尼德霍格巢穴 120／70、迷霧森林 140／99、飛空艇襲擊 120／125、惡魔之塔 140／130、天空要塞 150／145、莎拉與芬里爾 160／145、達納托斯塔 200／180、懺悔之墓 230／220、墮落天使冰蛞蝓 220／215、終極拉斯甘德 230／215、波利村 30～60／40～99、獸人的記憶 30／40～99。
6. 已經找到資料、還沒做：戰死者之墓王卡卡冊（官網 219694，13 張、每張 7.692%）。
7. Claude 版的 index.html 有一層外殼（<!doctype …><body> 和結尾 </body></html>），rel.py 做出來的只有內容；用檔案發布工具時要從線上版抄外殼包上去再發布。

# v588 補充（第 9 批：b9.py → b9i.py，都不能重跑兩次）
1. **更新紀錄每一項一定是 [分類, 內容]**（分類：新增／調整／修正）。寫成純文字小百科會只顯示前兩個字（v585～v587 就是這樣壞的）。rel.py 現在會用 note.py 自動轉換，小百科頁面也能讀純文字。
2. 跑 b9.py 前要有 web/prob9.json：prob.py 的 tab('Fallen_Card_Album_TW') 存成 {"Fallen":…}。
3. E25.tomb：{mid:[三轉分身],mvp:[三轉 MVP]}，index.html 的 tombKill／tombPick／tombView 處理召喚（ROOT.tomb 帳號共用；S.tombQ 是等著出現的魔物）。這 26 隻不放進地圖清單，所以道館、血腥樹枝抽不到。官方 MVP 有 2 小時冷卻，遊戲其他 MVP 都沒有冷卻，這裡也沒加。
4. 幻想廳 /db/monster/ID/ 有台版魔物等級、經驗和掉落率，/db/map/地圖代碼/ 有台版 MVP 召喚規則。
5. 還是暫定的：王卡卡冊的兌換券張數（300）；分身的掉落率和經驗（官方沒有資料）；巡邏副本的魔物數量（官方沒有戰鬥）。
6. 和仙境全書 /instance.html 比，還沒有的只剩各章節的劇情副本、轉職和活動副本。

# v589 補充（b10i.py，只改 index.html，不能重跑兩次）
1. 玩家反應「奧林帕斯披肩附魔失敗消失」：附魔和清除都不會弄壞奧林帕斯之翼-LT（官網 218901：清除成功率 80%，失敗裝備不會消失）。能重現的原因是清除附魔後變回素裝（代碼沒有 |），被回城整理當成一般裝備存倉或賣掉。
2. cfg.enKeep[代碼]＝清除附魔後變回素裝的裝備，回城整理固定留 1 件；enSwap 會自動設定／清掉，玩家在回城處理重新選「賣／存／不處理」也會清掉。ih()＝實際行為，ihR()＝玩家自己的設定（設定畫面用這個）。
3. 發布 Claude 版：外殼要和線上版一樣，發布前先用 v588 的內容加外殼比對線上 index.html 的 sha256，確定沒有別人改過。

# v590 補充（聖誕節活動，b11i.py，只改 index.html 和 wiki/index.html，不能重跑兩次）
1. 設定都在 XM（st 開始、end 掉落結束＝2027/1/1 00:00、ex 兌換結束＝2027/1/10 24:00、need、L 禮盒機率）。小百科活動頁另有一份 EV／EVL，要一起改。圖在 img/xsock.webp、img/xbox.webp。
2. 掉落在 xmKill（winReward 裡），直接進 ROOT.stor，不走 drops，所以不受倍率影響。離線用 xmNow()（FF.t0+FF.now）判斷時間，長時間推算用 xmSkip，只算活動期間內的時間。
3. 收活動：過了 1/10 分頁會自動不見（還有禮盒的玩家會留著），小百科首頁的活動卡也會自動不見；小百科上方選單的「聖誕活動」要手動拿掉。聖誕襪和禮盒的道具資料不要刪，不然玩家的禮盒會壞掉。
4. v591：掉落率改成一般怪 10%、BOSS 級 30%（數量不變，MVP 不變）。掉落率寫在 xmKill、xsock 說明、xmView 和小百科 vEvent 四個地方。

# v592 補充（b12i.py，手機分頁按鈕）
1. tapFix()：分頁列和下方狀態列在 touchend 直接觸發，不等 click；滑動超過 14px 或畫面有捲動就不算。
2. lastTouch 改成整頁都記（原本只有 panel），碰畫面後 1.8 秒內不自動重畫；自動重畫的間隔＝上次重畫花的時間 ×50（最多 10 秒）。

# v593 補充（b13i.py，改 index.html 和 wiki.py，不能重跑兩次）
1. 商店「元素・符咒」分頁＝ELSH（只是把道具商人賣的東西集中列出來）；四屬性靈礦石、靈原石（ELORE）在所有城鎮的 s.tool。原石 6,000z：低於約 5,800z 時，折扣買＋元素分析拆成礦石＋高價賣出會無限賺錢，不要調低。SHALIAS＝商店搜尋的別名（搜「符文」找得到符紙）。
2. 兌換共用：exCtl（換 1／輸入數量／全換，全換要按兩次）、exQ（讀數量）、exDo（一次扣完）。新的材料兌換直接用這三個。
3. rndDrop(k)＝掉落時就帶隨機能力、還沒精煉／插卡／附魔的裝備（E24.ero、VIVSET），撿取和回城處理照原型的設定。穿過、卸下、手動從倉庫拿出來的會記 cfg.ih[代碼]={act:'none'}（rdMine）；裝備組合、自動換武器用到的不動（gearUse）；rdClean 清掉用不到的代碼。倉庫畫面用 rdRows／rdHead 收成一行。
4. 離線推算：這類裝備照推算擊殺數重新擲（以前是複製抽樣到的那幾件，能力全部一樣）。
5. 離線存倉推算的問題在 v594 修好了。
6. wiki.py 現在也會同步商店、價錢、重量、賣價。

# v594 補充（b14i.py，只改 index.html，不能重跑兩次）
離線超過 6 小時的推算：FF.st＝抽樣期間自動存倉（+）和倉庫補給（−）的帳本；有進出倉庫的道具用「所有角色背包＋倉庫」的淨增加 ×k，直接加進倉庫，不再放大背包。以後新增會自動把背包東西搬進倉庫的地方，也要記 FF.st，不然離線會少算。

# v595 補充（b15i.py，只改 index.html，不能重跑兩次）
角色健檢的危險難度篩選：ui.advRk（0 全部、1 低、2 中、3 高），advRkLv 是分級標準（0.25／0.6，和表格「危險」欄一樣）。advCalc／advDropCalc 的 top 現在存全部地圖，要顯示幾名用 advRkPick(清單, 名次數) 取，不要直接用 A.top 畫表格。

# v596 補充（b16i.py，只改 index.html，不能重跑兩次）
1. 寫 localStorage 的主存檔一律用 putSave(文字)：滿了會先刪「最佳進度」備份（-best）再試；失敗記在 SV（why＝full 空間滿／block 瀏覽器不給存），svWarn() 跳紅色警告（連續 2 次失敗、而且雲端存檔也沒作用才跳）。不要再直接 localStorage.setItem(KEY,…)。
2. SVCAP＝250 萬字，是保守的上限（實測 Chrome 一個網站約 520 萬字；iPhone 沒實測）。70%、90% 會寫一行紀錄。
3. rdScore＝隨機能力裝備排名（每條能力 ÷ 可能的最大值後加總；最大值由 rdMax 從 ER_P／RO_G 算）。以後新增會自動帶隨機能力的裝備種類，rdMax 也要認得它的能力池。

# v597 補充（b17i.py，只改 index.html，不能重跑兩次）
1. 存檔變大的原因不是倉庫：是每個角色的 stats.items（撿到的道具統計）、背包裡數量 0 的代碼、cfg.ih（v3xx 的 ihMig 幫每種道具寫了一筆）。slimSave() 載入後第一次存檔和之後每分鐘清一次；格式沒變，舊版也讀得懂。不要為了省空間改存檔格式：舊版快取頁讀不懂會變成新角色，把存檔蓋掉。
2. svParts()＝各部分佔多少，倉庫頁直接列出來。玩家說存檔大，先看這行。
3. 倉庫多選：ui.sm／ui.smS，勾選只改畫面、不重畫。smSafe＝「全選」會跳過的規則。清單列有 data-rk，賣光後用下一列對齊，畫面不會跳。
4. 忍者符咒 CHMAT 照 rAthena 新版 src/map/skills/ninja/*.cpp；台版說明沒找到數字。還沒做：滿 10 張時對特定鎧甲屬性的 ATK +30%。

# v598 補充（b18i.py，只改 index.html，不能重跑兩次）
1. 忍者四種符咒補齊：每張同屬性抗性 +2%（官網只寫「增加耐性」沒有數字，2% 來自日本玩家的傷害計算機 roratorio 的 resist-heal.js）；滿 10 張對被剋屬性敵人的物理傷害 +30%（kRO 2019/2/27 更新公告、rAthena、台版巴哈心得都一致），加在 E.ele，和裝備的「對○屬性敵人」相加。
2. CHMAT 的忍術加成已經和台版巴哈心得（4212 版 425074、420434）、kRO 公告、rAthena 對過，不用再改。
3. 查不到台版技能數字時，可以 clone github.com/roratorio-hub/ratorio（日版計算機原始碼，engine/ 底下）來對。

# v599 補充（b19i.py → b19j.py，只改 index.html，都不能重跑兩次）
1. 忍者四種符以**仙境全書的台版說明截圖**為準（使用者提供），蓋掉 v597、v598 照 rAthena 的寫法：風刃、火炎花每張 +20%（rAthena 是 10%）；2 秒變動詠唱、沒有固定；滿 10 張只剩「被剋屬性敵人物理傷害 +30%」，不再改武器屬性（2019 年改版，rAthena 還留著舊的）；地符是「武器＋裝備 ATK」+15%（charmAtk，乘在 eK），不是總傷害。**v598 第 2 點「不用再改」是錯的。**
2. S.charm={ele,n,q}：q＝每張的到期時間（S.clock），charmTick 在 tick 裡清。舊存檔沒有 q 會補滿 5 分鐘。約每小時用 120 張，自動補給 rsTo 買到 300 張。
3. 同時勾多種符時只維持目前那一種（其他顯示「不能並存」），用完或到期才換下一種。
4. 屬性抗性 +2% 不在截圖裡：官網寫「增加耐性」沒數字，2% 來自日本計算機。
5. 教訓：忍術數字以台版為準，rAthena 只當備援；沒看過台版數字的不要寫「已核對」。

# v600 補充（b20i.py，只改 index.html，不能重跑兩次）
1. 「物理命中傷害 +%」（E.ncP）：普攻和物理技能都算，該下沒爆擊才加。不支援的 24 招＝NCX，照台版公告 218126（岩漿噴發只有固定傷害段不支援，沒放進去；投擲石頭只有 rAthena 有列，照台版不放）。呼叫 physDmg 打技能時要傳 opt.nc＝技能代碼。
2. 職業頁「🔢 傷害公式」：fxCalc 照 physDmg／magDmg 的順序逐項列。**以後改傷害算法，fxCalc 要一起改**，改完跑 `gt.py tools/e25/fxt.js`，會逐招（約 450 招）比對公式和實際傷害；只有獵人 4 個陷阱會列出來（傷害本身有隨機加值），其他列出來就是有錯。
3. fxSpec＝用特殊算法的招式，只顯示「看上面的說明」。

# v601 補充（b21i.py，只改 index.html，不能重跑兩次）
1. 回復技能全部由 hiHeal(d,cap,self) 處理（取代 j3Heal、heal4），清單在 HEALS（順序就是優先順序）、HEALX（藥水投擲、緊急治療）；設定存在 cfg.healSk.m[代碼]={on,pct}，沒設過的照 healSk.on／pct。治癒術本身還是用 healSk.on／pct。新增補血技能要加進 HEALS、HSP、healUI 的 NT。改完跑 `gt.py tools/e25/healt.js`。
2. 以前治癒術永遠先放，高階治癒術、燦爛聖光、樞機主教的補血技能幾乎輪不到。被動技能（k:'passive'）不會出現在設定畫面，會自動施放的要另外做開關。
3. **台版技能數字可以直接讀**：仙境全書 https://ro.ntome.com/skill/sk_職業.js（pr、mo、su、kg、ob、bs、am、sl、kn、cr、wz、sa、as、rg、ht、ba、dc、sg、gs、snv…），curl 下載後 `python3 -I tools/e25/twsk.py sk_pr.js 技能代碼…`。data：FC 固定詠唱、VC 變動詠唱、SD 冷卻、GD 共同延遲、R 距離。只當 JSON 解析，不要執行。
4. 燦爛聖光「每位隊員 +2.5%」是 rAthena 的數字（台版只寫會隨隊員數增加）。博愛治癒的台版「恢復倍率 10%～40%」還沒對過，遊戲目前每級都一樣。
5. `shell.py 來源index.html 輸出檔 '</body></html>'`＝包上 Claude 版外殼；只給來源時列出 sha256，用上一版比對線上檔。測試瀏覽器不再關沙箱。

# v602 補充（b22i.py，只改 index.html，不能重跑兩次；素材由 fxkey.py 從綠底圖做出來）
1. 動畫共用 fxShow({t,label,html,steps,len,end,auto,btns})：結果先算好、存檔後才播，跳過＝直接執行 end。種類 t：box 開禮盒、rf 精煉；關掉記在 ROOT.ui.noFx[t]，畫面上用 fxChk(t,文字) 放開關。手機設定「減少動態效果」時直接顯示結果。
2. fxGift(數量,[[代碼,數量,機率%]])＝開禮盒；fxRef({r:'ok'|'dn'|'bk'|'sv',k,b,ttl,sub,by,stay})＝精煉。別的箱子要用動畫就呼叫 fxGift（標題文字寫死聖誕禮盒，要先改成參數）。
3. 樣式全部寫在 #fxPop 底下，不要用 .bar 之類遊戲已經有的 class。測試：`python3 tools/e25/fxshot.py`（真的按按鈕，截圖在 /tmp/fx_*.png）。
4. 沒用到的素材：發光武器（圖上寫死 +10，改用玩家自己的裝備圖示＋實際精煉值）。

# v603 補充（b23i.py，改 index.html 和 data/db3.js，不能重跑兩次）
1. **會自己施放的技能一律可以關**：清單在 AUTOS（代碼、說明、預設 SP%），設定存 cfg.autoSk[代碼]={on,pct}，施放的地方用 SLA(代碼) 取等級（關掉＝0），不要用 SLC。吸氣、吸氣攻預設關閉（AUTOD）。以後新增會自動施放的技能要加進 AUTOS；補血的加 HEALS、輔助的本來就有開關。
2. 吸氣關不掉的原因：careRes 裡「狂蓄氣 → 吸氣」每次只淨賺 10～15 SP，SP 低於 20% 時會一直循環、不打怪。現在吸氣至少隔 5 秒（遊戲自己的設定，官方沒有冷卻），也會扣 5 SP。
3. 吸氣攻＝每顆 1% Max SP（台版說明沒寫比例；rAthena 和使用者提供的 15 顆 ≒ 15% 一致），SP 10、冷卻 5 秒，只吸自己的（rAthena：一般地圖不吸隊友）。狂蓄氣上限 sphCap()＝5＋潛龍昇天等級。
4. 全氣注入＝自己的氣彈全部給 1 位隊友（自己要有 5 顆以上；以前 0 顆也能憑空補滿 5 顆）。
5. 還沒做：潛龍昇天的台版效果「MaxHP、MaxSP +技能等級%、維持爆氣狀態」，遊戲目前只有攻速和氣彈上限。三轉以上約 780 個技能在 data/db3.js 的 d（台版說明）是空的，遊戲畫面顯示的是 index.html 的 fd，所以玩家看得到說明。
6. 測試：`gt.py tools/e25/autot.js`，每行最後要是 OK。台版三轉說明可以查 ro567.com/tw/re/skill/技能ID（用 WebFetch）。

# v604 補充（b24i.py 倍率 → b24j.py 其他，都不能重跑兩次；b24j.py 的參數是附件轉成的 {代碼:[{n,max,d}]} JSON）
1. **四轉倍率以台版為準**：rAthena 現在的數字是韓版後來的調整。台版目前＝官網公告 217959（2025/11/03，`Guide_View?id=217959` 可以 curl），和泡泡RO圖鑑 https://rodb.poplab.tw/twro/jobs/職業.html（用 WebFetch 讀）一致。台版再調整時，照新公告改 R4 那幾行，並更新 tw604.js 的 G 表。三轉基礎職業平衡在 `Notice/Notice_Tab?id=54928～54933`。
2. 使用者附件（698 招台版說明）偶爾有過期的：第三擊:懲治寫 7850%，公告已改 9450%；冷卻時間引用巴哈舊文，沒有照改。
3. 技能說明：SKT 的 d → SK[id].tw，技能頁「📖 台版說明」顯示。非台版來源的 6 招（鋼製喙、緩毒術、尋找礦石、三連攻擊、魔力減免、高階拳刃修練）沒有放進去。
4. 補實作：潛龍昇天（MaxHP／SP +Lv%、維持爆氣）、聚集、手推車加速、死亡峽谷；召喚元素球 Lv2 一次 5 顆（SP 在 db4.js，會蓋掉 db3）。
5. ROOT.instF[tower／dojo／dun:代碼]={難度:原因}＝副本上次未成功；instRec 在 instEnd 記，同難度或更高通關才清掉。failTag 畫紅字、failAt 給「全選，跳過上次未成功的」用。
6. 還沒確認：天龍氣息的 MaxHP 係數（公告 12.5% → 25%，遊戲沒學天龍光環時是 12.5%）；爆氣散彈的「爆氣等級」加成（台版只寫會增加，遊戲固定 +1000%）；魔力凍結、焰魔散彈、終極犧牲的冷卻（附件和 rAthena 不同）。
7. 測試：`gt.py tools/e25/tw604.js`（54 招倍率＋輔助＋副本紀錄）、`fxt.js`、`autot.js`。

# v605 補充（b25i.py，只改 index.html，不能重跑兩次）
裝備的組合名稱（代碼有 |）會快取在 BASE。讀存檔時就組好的，會留著 enfix／nm 改名前的舊名稱（例：〈智力符文3〉其實是魔力尼夫3），數值不受影響。程式最後一段統一清掉快取重組；以後加改名、改資料的程式都要放在它前面。

# v606 補充（b26i.py，只改 index.html 的顯示，不能重跑兩次）
1. 玩家反應「爆炎龍沒吃到火符」：實戰和公式本來就有算，截圖的 633.3%＝基本 300%＋10 張火符 333.3%（合計 +1000% 分 3 下），只是畫面沒拆開寫，被當成基礎倍率。SK[id].chm={e 屬性,v 每張%,h 分幾下,m0 不含符的倍率}；chmTxt＝說明後面那段。
2. 台版數字來源：仙境全書 sk_ob.js（忍者技能在這個檔，不在 sk_nj.js）：爆炎龍 Lv5 合計 900%，火符每張 +100%。
3. 測試：`gt.py tools/e25/chmt.js`（8 招 × 符數，公式＝實際；最後一段真的跑 fight()）。

# v607 補充（b27i.py，只改 index.html，不能重跑兩次）
1. **範圍技只看 isAoe(sk)**（實戰和說明標籤共用）：四轉以 sk.aoe 為準，不用再手動加進 AOE 名單；三轉以前還是看 AOE 名單。官方資料欄位和台版說明不同的寫在 AOE4X。
2. 四轉（sk.p4）波及時，每隻怪各自算倍率（種族、狀態），追加攻擊 follow4、異常、烙印／噩夢 tst4 都會給到旁邊的怪（side4）。第二擊／第三擊、虎高空亂打、死侍破滅只打得到有標記的怪（NEED4T）。
3. 波及的傷害選項（爆擊、遠／近距離加成、致命塗毒例外）現在和主目標一樣，三轉以前的範圍技也適用。
4. HITS4＝次數會變的招式：瞬間斬擊 3／5／7、雙重怪物互擊（台版只寫最多 5 下，每多 1 隻 +1 是推定）、戰斧踏滅雙手斧 3 下、強力粉碎在戰斧踏滅中 7 下。
5. 還沒做的條件次數（台版說明有寫）：爆炸炸藥 5、混亂的荊棘 4、野蠻衝擊 5、追擊突斷 7、追襲射擊 3、夜裡的警惕（格林）7、螺旋射擊（榴彈槍）2、四方神符 2～7、第三擊:火焰彈 2～3、深淵墳場 2。裝備自動念咒（autoCast）還是只打單體。
6. 範圍大小標籤 area4 從台版說明的 N×N 讀；遊戲沒有座標，聚在一起的怪都算在範圍內。
7. 測試：`gt.py tools/e25/aoet.js`（全部四轉範圍技＋五招斧頭真的跑 fight）。
