---
name: din-clay-stopmotion-code
description: Din版繪本動畫「Din 黏土定格」程式碼路線。用 Blender + Python 把繪本逐頁重做成圓胖黏土、指紋壓痕、12fps 定格感的 16:9 華麗走動動畫：角色真的走進場、跳、歡呼，鏡頭推移、景深、燈串、彩帶、窗外下雪，配 Din 的配音與整句字幕。Use when Din wants 黏土 / claymation storybook animation made with code (no AI video), or when no AI video tool is available.
---

# Din 黏土定格｜程式碼路線 Skill

先讀 `../../shared/SKILL.md`（共通步驟＋注意事項）。這份只講「每一頁的畫面怎麼用程式碼做出來」。
畫風規格對應包裡的 18 黏土定格，這裡是 Din 自己定下的程式碼版本。

![Din 黏土定格範例畫面](example.jpg)

範例畫面是 `templates/scene_template.py` 算出來的一格，角色都是原創的示範角色。放進 repo 的範例圖一律用原創角色，不放原書角色的畫面。

## 什麼時候走這條路
- Din 說要用程式碼做、不用 AI 生影片。
- 沒有 AI 影片生成工具，或用了會花掉她大量額度。先跟她說兩條路的差別，讓她選。
- 程式碼路線的好處：角色長相、數量、顏色每一格都一樣，不會跑掉；代價是算圖慢，要先排時間。

## Din 黏土定格｜畫風規格
- 質感：霧面黏土、手捏的輕微不平、局部指紋壓痕（`clay()` 材質已做好）。
- 角色：圓胖。身體是一顆大圓球加圓肚子，手腳短短圓圓；小角色比大人矮胖。
- 臉：短粗斜線的閉眼笑、腮紅、厚厚的嘴（`round_buddy(eyes='closed')`）。原書角色若是圓眼就用 `eyes='dot'`。
- 數量、顏色、配件照原書：先列清單，每頁抽幀對一次（幾隻、帽子顏色、圍巾、頭巾、雞冠…）。
- 背景畫滿：室內要有牆、窗、窗外下雪、燈串、樹或家具；戶外要有雪地、山丘、樹。不留白底。
- 節奏：12fps 定格感，鏡頭帶一點點手持微抖；輸出轉 24fps。
- 華麗走動版（Din 要的版本，不做陽春版）：
  - 角色真的會走：從畫面外走進來、走到定點再轉身，走路有左右搖擺、抬腳、擺手（`animate()`）。
  - 有動作：歡呼舉手（`cheer`）、跳（`bounce`）、祈禱（`pray`）、擁抱前傾（`leanf`）。
  - 鏡頭會動：慢慢推近或平移，景深對焦在主角（`camera(focus=…, fstop=…)`）。
  - 氣氛：會閃的燈串（`light_string`）、耶誕樹燈（`xtree`＋`twinkle_tree`）、彩帶落下（`confetti`）、下雪（`room(snow=True)` / `snowfall`）。

## 做法

### 0. 環境
- `python3 -m venv venv && venv/bin/pip install bpy skia-python numpy pillow`（bpy 是 Blender 的 Python 模組，要 Python 3.13）。
- Linux 若出現 `libEGL.so.1` 找不到：`apt-get install -y libegl1`。
- 需要 ffmpeg（含 libass 字幕）。

### 1. 先做樣片給 Din 挑
- 挑原書最熱鬧的一頁（例如派對頁），用 `templates/scene_template.py` 改，做 6–8 秒。
- 先算 1–2 張靜止畫格自己看（`-- /tmp/t/f_ 66:66 8 640 96`，十幾秒就好），角色有沒有黏在一起、有沒有被擋住、鏡頭有沒有切到頭。
- 樣片合上字幕、狀聲詞給她看，她說「照這樣做整本」才往下。她說要調哪裡，只改那裡再出一版。

### 2. 一頁一支場景腳本
- 複製 `templates/scene_template.py` 成 `pXX_頁名.py`，開頭註解寫這頁發生什麼（照原書）。
- 函式庫 `lib/clay_lib.py` 提供：
  - 材質：`clay(name, 色碼)`、`stripes()`、`add_color()`、調色盤 `M['red']` 等。
  - 形狀：`sphere` `cone` `cyl` `box` `torus` `lump`（手捏不平）。
  - 角色：`round_buddy()` 小角色、`grownup()` 大人（頭巾、雞冠、毛衣、圍裙、提籃子或袋子都是選配）、`buddies()` 一排小角色、`hat_set()` 帽色組。
  - 場景：`room()` `outdoor_snow()` `xtree()` `big_tree()` `present()` `poinsettia()` `light_string()` `snowfall()` `confetti()`。
  - 動作：`animate(角色, NF, keys=[(秒, x, y, 朝向角度)…], armf=, hopf=, leanf=)`，搭配 `cheer()` `pray()` `bounce()` `chain()`。
  - 鏡頭燈光：`camera()` `std_lights()` `area()` `point()` `world()`，最後 `render(NF)`。
- 每頁長度（NF）照配音：這頁從開始念到下一頁開始的秒數＋0.5 秒，乘 12。配音長就讓動作延續（走、揮手、燈閃、雪落），不要停在最後一格。
- 角色之間至少隔 2.8 單位，不然會黏成一團；被桌子、杯子擋到臉就把東西移開或把角色墊高。
- 同一個場景（例如同一個房間）的元件寫成函式共用，前後頁看起來才是同一個地方。

### 3. 算圖
- `templates/render_scene.sh 場景.py 輸出資料夾 總格數 [平行數] [samples] [寬]`，預設 14 samples、寬 960（合成時放大到 1280x720）。
- 速度參考：4 核心雲端電腦約 13 秒一格；一本 16 頁、2 分半左右，大約 1,700 格、5–6 小時。開工前先跟 Din 說大概要多久。
- 先算前 3–4 頁，合成預覽給她看（make_film.py 第三個參數），其餘頁繼續在背景算。
- 雲端電腦重開機會清掉 /tmp；畫格和腳本放在專案共用資料夾，或寫好接力腳本，每頁算完留記號。

### 4. 合成、自查、交付
- 照 `../../shared/SKILL.md` 第 5–8 步：時間表 → `make_film.py` → `check_film.sh` → 問她交付方式。
- 自查重點：每頁角色數量與顏色、配件；有沒有物件算出來變黑團（挖空的形狀、太薄的面最容易）；字幕不擋臉；沒有定格。

## 紅線
- 不用書頁照片推拉縮放冒充動畫；照片只當構圖參考。
- 不交陽春版：角色只站著搖、鏡頭不動、背景空的，都不合格。
- 不默默換畫風：她選定黏土，就整本黏土；要換先問她。
- 書頁照片、她的錄音、成品影片不放進 repo。
