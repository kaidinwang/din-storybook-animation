# Din 繪本動畫｜配音對齊：把整本配音聽寫成「每個字幾秒」
# 用法：python3 align_voice.py 配音.mp3 輸出資料夾 [模型=small]
# 產出：words.json（[開始秒, 結束秒, 字]）、words_readable.txt（每行一句＋開始秒，找每頁從哪一秒開始用）
# 需要：pip install faster-whisper（模型第一次會從 huggingface.co 下載）
import sys, os, json
from faster_whisper import WhisperModel
audio, outdir = sys.argv[1], sys.argv[2]
size = sys.argv[3] if len(sys.argv) > 3 else 'small'
os.makedirs(outdir, exist_ok=True)
model = WhisperModel(size, device='cpu', compute_type='int8')
segs, _ = model.transcribe(audio, language='zh', word_timestamps=True, vad_filter=True,
                           initial_prompt='以下是繁體中文的繪本故事。')
words, lines = [], []
for s in segs:
    for w in s.words:
        words.append([round(w.start, 2), round(w.end, 2), w.word.strip()])
    lines.append(f'{s.start:7.2f}  {s.text.strip()}')
json.dump(words, open(os.path.join(outdir, 'words.json'), 'w'), ensure_ascii=False)
open(os.path.join(outdir, 'words_readable.txt'), 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
# 提醒：聽寫可能是簡體或錯字，字幕要照書上／使用者念的字改寫，秒數照這裡用。
