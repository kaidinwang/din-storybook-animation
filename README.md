# Din 繪本動畫 Skill 包 — 50 種畫風

一種畫風一支 skill，套用後整本繪本（角色、場景、道具）都轉成該畫風，故事與角色長相、數量、顏色照原書定版，只換質感與畫法。

## 兩條路線，一個包

同一本書，畫面可以用兩種方式做出來。步驟大多一樣，只有「每一頁的畫面怎麼做」不同，所以放在同一個包，共通的部分只寫一份。

| 路線 | 畫面怎麼來 | 適合 | 放在哪 |
|---|---|---|---|
| AI 生影片 | Muse／Runway／Kling／Pika 等逐頁重演 | 要 50 種畫風任選、細緻筆觸 | 下面 50 種畫風資料夾 |
| 程式碼生影片 | Blender＋Python 逐頁搭場景、寫動作、算圖 | 角色長相每一格都不能跑掉、沒有 AI 影片工具或不想花額度 | [code-route/](code-route/) |

- **共通步驟＋注意事項**（兩條路線都先讀）：[shared/SKILL.md](shared/SKILL.md)。拆書頁、配音稿、配音、配音對齊、字幕、合成、自查、交付、版權，附可直接用的腳本（`shared/scripts/`）。
- **程式碼路線**：[Din 黏土定格（程式碼版）](code-route/din-clay-stopmotion/SKILL.md)。圓胖黏土、指紋壓痕、12fps 定格、華麗走動版（角色走進場、跳、歡呼，鏡頭推移、景深、燈串、彩帶、下雪），對應畫風 18。

![Din 黏土定格（程式碼版）範例畫面](code-route/din-clay-stopmotion/example.jpg)

- 50 種畫風都可以走 AI 生影片路線；程式碼路線目前做好黏土定格，之後再補其他畫風。

## 用法（AI 生影片路線）
1. 選畫風（下表）→ 2. 照下面定版分類決定要不要定版 → 3. 需要定版的先確認 → 4. 先試作1段 → 5. 逐頁 AI 生影片 → 6. 翻書開頭／蓋書結尾、淡入淡出、不定格、字幕整句 → 7. 自查數量顏色配件過關才交付。

## 共通紅線
- 每一頁必須重新做成會動的動畫（AI 生影片或程式碼路線），照片不可直接當畫面；禁止照片推拉搖移（Ken Burns）冒充動畫。
- 沒有影片生成工具時，先說明可以改走程式碼路線，讓使用者選；不可默默降級成照片幻燈片。
- 該定版的等級不可跳過確認；A 級試作過關不用逐頁定版；交付前抽幀自查，不合格段落單獨重生。

## 50 種畫風對照表

![50種畫風圖片](reference/storybook-50-styles-images.jpg)

| # | 畫風 | 特色 | 適合繪本 | Skill |
|---|---|---|---|---|
| 01 | Zoology扁平粉彩 | 扁平色塊、乾淨留白、動物特徵清楚 | 動物科普、單字卡 | [zoology-flat-pastel](01-zoology-flat-pastel/SKILL.md) |
| 02 | 小雞細緻水彩 | 細緻水彩色鉛筆、畫面滿、耶誕溫暖 | 節慶、家庭故事 | [chick-watercolor](02-chick-watercolor/SKILL.md) |
| 03 | 紙偶剪紙 | 紙紋、剪邊、層次陰影、桌面舞台 | 童話、寓言 | [paper-puppet](03-paper-puppet/SKILL.md) |
| 04 | 蠟筆粉彩 | 蠟筆塗抹、紙紋、色鉛筆邊 | 睡前故事、幼兒 | [crayon-pastel](04-crayon-pastel/SKILL.md) |
| 05 | 民間動物水粉 | 擬人動物、閉眼笑、圖案密 | 動物、鄉村故事 | [folk-animal-gouache](05-folk-animal-gouache/SKILL.md) |
| 06 | 手繪水彩留白 | 水彩暈染、大留白、詩意 | 抒情、夢境 | [watercolor-whitespace](06-watercolor-whitespace/SKILL.md) |
| 07 | Chibi可愛大頭 | 大頭小身、腮紅、大眼睛 | 搞笑、日常 | [chibi-cute](07-chibi-cute/SKILL.md) |
| 08 | 中國水墨 | 墨色濃淡、飛白、留白意境 | 神話、山水 | [chinese-ink](08-chinese-ink/SKILL.md) |
| 09 | 工筆重彩 | 細線勾勒、礦物色、精緻 | 古典、節慶 | [gongbi](09-gongbi/SKILL.md) |
| 10 | 浮世繪 | 木刻線條、平面色塊、浪紋 | 海洋、日本故事 | [ukiyo-e](10-ukiyo-e/SKILL.md) |
| 11 | 年畫木刻 | 紅金配色、粗線、吉祥圖案 | 過年、民俗 | [new-year-woodcut](11-new-year-woodcut/SKILL.md) |
| 12 | 剪紙窗花 | 單色剪影、鏤空對稱 | 節慶、影子戲 | [paper-cut](12-paper-cut/SKILL.md) |
| 13 | 皮影戲 | 半透明皮影、側面剪影、燈光 | 傳說、戲劇 | [shadow-puppet](13-shadow-puppet/SKILL.md) |
| 14 | 摺紙Origami | 紙摺痕、幾何面、低多邊 | 動物、幾何啟蒙 | [origami](14-origami/SKILL.md) |
| 15 | 立體書Pop-up | 紙雕層次、翻頁彈起 | 驚喜、互動書 | [pop-up-book](15-pop-up-book/SKILL.md) |
| 16 | 拼貼Collage | 雜誌碎紙、布料、混合媒材 | 創意、環保 | [collage](16-collage/SKILL.md) |
| 17 | 毛氈Felt | 羊毛氈質感、柔邊、手工 | 溫暖、幼兒 | [felt](17-felt/SKILL.md) |
| 18 | 黏土定格 | 黏土指紋、圓潤、定格感 | 搞笑、食物 | [claymation](18-claymation/SKILL.md) |
| 19 | 毛絨玩具 | 絨毛、縫線、柔軟光 | 睡前、安撫 | [plush-toy](19-plush-toy/SKILL.md) |
| 20 | 木製玩具 | 原木紋、圓角、積木感 | 啟蒙、建築 | [wooden-toy](20-wooden-toy/SKILL.md) |
| 21 | 針織編織 | 毛線紋、針腳、溫暖 | 冬天、家庭 | [knitted](21-knitted/SKILL.md) |
| 22 | 刺繡布藝 | 繡線、布紋、手工圖案 | 鄉村、花草 | [embroidery](22-embroidery/SKILL.md) |
| 23 | 馬賽克鑲嵌 | 小磚拼圖、亮面、圖案 | 海洋、城市 | [mosaic](23-mosaic/SKILL.md) |
| 24 | 彩色玻璃 | 黑鉛線、透光色塊 | 教堂、魔法 | [stained-glass](24-stained-glass/SKILL.md) |
| 25 | 粉筆黑板 | 黑板粉筆、擦痕、手寫感 | 學校、知識 | [chalk-blackboard](25-chalk-blackboard/SKILL.md) |
| 26 | 白板塗鴉Doodle | 黑線塗鴉、簡單表情 | 幽默、日常 | [doodle](26-doodle/SKILL.md) |
| 27 | 彩色鉛筆 | 鉛筆排線、紙紋、輕柔 | 自然、校園 | [colored-pencil](27-colored-pencil/SKILL.md) |
| 28 | 油畫棒 | 厚重蠟質、鮮豔、粗獷 | 情緒、風景 | [oil-pastel](28-oil-pastel/SKILL.md) |
| 29 | 水粉Gouache | 不透明、霧面、色塊飽和 | 海報、動物 | [gouache](29-gouache/SKILL.md) |
| 30 | 數位扁平向量 | 向量形狀、無紋理、現代 | 科普、城市 | [flat-vector](30-flat-vector/SKILL.md) |
| 31 | 等距Isometric | 45度俯視、小世界模型 | 城市、農場 | [isometric](31-isometric/SKILL.md) |
| 32 | 微縮模型 | 真實小模型、景深、手工屋 | 小鎮、聖誕村 | [miniature-diorama](32-miniature-diorama/SKILL.md) |
| 33 | 軟3D黏土渲染 | 圓潤3D、柔光、糖果色 | 幼兒、產品故事 | [soft-3d-clay](33-soft-3d-clay/SKILL.md) |
| 34 | 低多邊LowPoly | 三角面、幾何、漸層天空 | 冒險、自然 | [low-poly](34-low-poly/SKILL.md) |
| 35 | 像素Pixel | 方塊像素、復古遊戲 | 遊戲、冒險 | [pixel-art](35-pixel-art/SKILL.md) |
| 36 | 漫畫Manga | 網點、速度線、表情誇張 | 校園、搞笑 | [manga](36-manga/SKILL.md) |
| 37 | 少女漫畫 | 閃亮眼睛、花朵、夢幻 | 友情、夢想 | [shojo-manga](37-shojo-manga/SKILL.md) |
| 38 | 復古50年代 | 印刷網點、有限色、懷舊 | 家庭、廣告風 | [retro-1950s](38-retro-1950s/SKILL.md) |
| 39 | 中世紀現代 | 幾何、芥末色、簡潔構圖 | 設計、城市 | [mid-century-modern](39-mid-century-modern/SKILL.md) |
| 40 | 新藝術ArtNouveau | 曲線藤蔓、金邊、優雅 | 花草、仙子 | [art-nouveau](40-art-nouveau/SKILL.md) |
| 41 | 裝飾藝術ArtDeco | 對稱幾何、金黑、奢華 | 城市、舞會 | [art-deco](41-art-deco/SKILL.md) |
| 42 | 包浩斯Bauhaus | 紅黃藍、圓方三角 | 形狀啟蒙 | [bauhaus](42-bauhaus/SKILL.md) |
| 43 | 北歐極簡 | 低飽和、留白、幾何動物 | 幼兒、生活 | [scandinavian-minimal](43-scandinavian-minimal/SKILL.md) |
| 44 | 鄉村Cottagecore | 碎花、田園、暖光 | 農場、烘焙 | [cottagecore](44-cottagecore/SKILL.md) |
| 45 | 夢幻粉彩夜空 | 星空、粉紫漸層、發光 | 睡前、魔法 | [dreamy-pastel-night](45-dreamy-pastel-night/SKILL.md) |
| 46 | 霓虹夜晚 | 深藍底、霓虹光邊 | 城市夜、節慶 | [neon-night](46-neon-night/SKILL.md) |
| 47 | 復古泛黃 | 舊紙、棕褐、懷舊照片感 | 回憶、歷史 | [vintage-sepia](47-vintage-sepia/SKILL.md) |
| 48 | 墨西哥民間 | 鮮豔圖騰、花卉、骷髏節 | 節慶、文化 | [mexican-folk](48-mexican-folk/SKILL.md) |
| 49 | 非洲圖騰 | 幾何圖騰、大地色、節奏 | 草原、動物 | [african-pattern](49-african-pattern/SKILL.md) |
| 50 | 原住民點畫 | 點狀圖案、大地色、符號 | 自然、傳說 | [aboriginal-dot](50-aboriginal-dot/SKILL.md) |

## 定版分類（不是每一本都要逐頁定稿）

定版圖很花時間，所以先分級。第一本 Zoology 動物特徵明顯、扁平色塊，不定版也過關，所以快；小雞粗線眼、香腸嘴太特殊，才需要完整定版。

- **A 試作先行**（不用逐頁定版）：01 Zoology扁平、10 浮世繪、12 剪紙、13 皮影、14 摺紙、25 粉筆黑板、26 塗鴉、30 向量、34 低多邊、35 像素、38 復古50、39 中世紀現代、42 包浩斯、43 北歐極簡。先試作 1 段，沒跑掉就直接做。
- **B 角色定版**（其餘多數畫風）：先定 1 張角色＋畫風圖，逐頁只定關鍵頁，不用每一頁都定。
- **C 完整定版**（角色＋逐頁）：02 小雞水彩、09 工筆、17 毛氈、18 黏土、19 毛絨、21 針織、22 刺繡、32 微縮模型、33 軟3D黏土、44 鄉村、45 夢幻夜空、47 復古泛黃、50 點畫。細緻質感最容易跑，省不得。

不管哪一級，角色長相特殊、同種角色很多隻靠顏色分辨、爸媽容易變物種或變色、原書畫面很滿，就直接升級 C。試作段抽幀發現數量／顏色／配件跑掉，只重生該段或升級定版，不要整本做完才發現。每支 skill 裡都標了自己的等級和修法。

## 版權聲明

- 本 skill 包僅供學習與教學示範使用。
- 繪本的文字、插畫與角色版權歸原作者／出版社所有；把畫風轉換成另一種風格，不代表取得原書的任何權利。
- 個人學習、課堂示範之外，公開發布、販售、募資或商業使用改作影片前，請先取得原權利人的授權。
- 請勿把整本受版權保護的繪本原文、整套內頁圖上傳或散布；教學引用請只用必要範圍並標明出處。
- 使用者自行上傳的素材與生成結果，其使用責任由使用者自行確認。

範例片段：各畫風陸續補上短片段預覽（整支影片放外部連結，倉庫保持輕）。
靈感來自公開畫風概念，規格為 Din 原創，不複製他人程式碼／素材。
