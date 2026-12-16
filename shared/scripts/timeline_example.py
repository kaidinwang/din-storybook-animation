# Din 繪本動畫｜時間表範本（make_film.py 讀這個檔）
# 原則：配音是主軸。每一頁從配音念到那一頁的第一個字開始，時間都是整支影片的絕對秒數。
# 秒數從 align_voice.py 產生的 words.json 抄（看 words_readable.txt 找每頁第一個字）。

AUDIO = 'voice/voiceover.mp3'     # 整本配音（可含背景音樂，原封當聲軌）
TOTAL = 60.0                      # 聲軌總長（秒）
FONT_DIR = 'fonts/'               # 放 GenSenRounded2TW-B.otf、GenSenRounded2TW-H.otf
TITLE = ('書名放這裡', 0.8)        # 封面頁跳出的大標題（字, 出現秒）；不要就設 None
END_CARD = ('故事結束了！', '《書名》　文．圖／作者　譯／譯者')   # 結尾卡；不要就設 None

# (頁面代號, 畫格前綴, 開始秒, 從第幾格開始用)。最後一行 'end' = 結尾卡（最後一格慢慢推近）
SCENES = [
    ('p01', 'renders/p01/f_', 0.0, 0),
    ('p02', 'renders/p02/f_', 6.2, 0),
    ('p03', 'renders/p03/f_', 15.8, 0),
    ('end', None, 52.0, 0),
]
# 字幕：(開始秒, 結束秒, 一句話)。照配音實際念的字寫，一句一行，整句直接出現。
SUBS = [
    (6.4, 8.9, '期待好久的那一天，終於到了！'),
    (16.0, 18.2, '大家一起出門吧！'),
]
# 狀聲詞（黃色跳字）：(字, x, y, 字級, 出現秒, 停留秒)。畫面 1280x720，避開角色的臉。
POPS = [
    ('哇！', 640, 110, 96, 6.5, 1.4),
    ('嘿咻！', 1040, 230, 64, 16.2, 1.3),
]
# 小音效：(名稱, 秒)。名稱：page sparkle hop twinkle step confetti toot chirp
SFX = [('page', 6.2), ('sparkle', 6.5), ('page', 15.8)]
