---
name: storybook-animation
description: Turn a children's picture book into a 16:9 full-frame animated story video in the locked Zoology flat pastel style, with magical book opening/closing, whole-sentence subtitles, narration and synced review. Use when user uploads picture-book pages and wants the Zoology style.
---

# 繪本動畫 Skill（Din 版）— Zoology 畫風路線

## 畫風鎖定（最重要，避免陽春）
- 統一畫風＝《Zoology for Babies》：扁平色塊、粉彩、圓潤、細緻乾淨、背景畫滿場景（不可白底）、16:9 滿版。
- 任何繪本套用本 skill，都先轉成這個畫風；不要每本書各跑一種畫風，也不要寫實、3D、羽毛紋理、粗黑框。
- Prompt 關鍵字：`flat-color pastel storybook, soft rounded shapes, clean fine outlines, full painted background, cheerful, NOT 3D, NOT realistic, no text, no watermark`
- 有定版參考圖時，每段生成都附參考圖；沒有參考圖時先做定版圖（見下），不可直接整支生成。

## 定版流程（不可跳步）
1. 拆頁：封面＋每頁照片依序整理，逐頁抄內容、列主角清單；缺頁先問，不猜。先看完原稿再寫配音稿。
2. 角色定版圖：先出 1 張角色＋畫風定版圖給使用者確認（長相、顏色、配件、數量）。
3. 逐頁定版圖：確認後逐頁生定版圖，總表給使用者確認；背景畫滿、場景彼此可區分。
4. 逐頁生影片：拿定版圖當參考逐頁生成，先 1 段試作確認，再做全部；每段約 10 秒。
5. 組裝＋自查後才交付（見組裝規格與自查清單）。

## 紅線
- 必須用 AI 影片生成工具把每一頁重新生成成會動的動畫，照片不可直接當畫面。
- 禁止照片推拉搖移（Ken Burns）、淡入淡出、加特效冒充動畫；那是照片幻燈片，不合格。
- 需要影片生成（Muse／Runway／Kling／Pika 等）＋TTS＋FFmpeg；沒有影片生成工具必須先明說做不到真正動畫，讓使用者決定，不可默默降級。
- 生成 Prompt 模板：`16:9 full-frame animated storybook scene, flat-color pastel Zoology style matching the reference, characters actually move and act out the story, full painted background, no text, no subtitles, no watermark, cheerful children's music`

## 組裝規格
- 開頭：華麗魔法翻書，書自己翻頁、無真人手、鏡頭走進書裡；完整播完淡入第一頁。
- 結尾：最後一幕完整播完淡出，接蓋書結尾；開頭與結尾是同一本書、同一封面。
- 轉場：每段之間 0.8–1.2 秒交叉淡入淡出，不硬切。
- 不定格：配音較長用慢速延長或 loop 保持動作，禁止尾格定格／定格閃爍。
- 字幕：整句直接出現（不用打字機，會閃爍），與配音同句，源泉圓體、字大一點、白字黑邊置中下方。
- 狀聲詞：移出字幕，畫面內黃色大字跳出，與聲音同步。
- 音樂：配合主題、壓低不蓋配音，開頭結尾可稍大。
- 畫面：16:9 滿版，不用兩邊模糊延伸，不裁頭。

## 自查清單（交付前自己檢查，不讓使用者抓錯）
- 抽幀總表逐段看：畫風一致、角色數量／顏色／配件正確、物種不跑掉、背景畫滿。
- 字幕＝配音同句；轉場有淡入淡出；freezedetect 無 2 秒以上定格。
- 複習段（若有）：逐隻截圖核對名字與畫面對上才上字卡，正常速度、唸完停頓約 0.85 秒。
- 不合格的段落單獨重生，不要整支交差；發現錯誤先承認再修。

## 適用場景
英文單字卡／注音卡／閃卡、課本講義、產品型錄、菜單旅遊手冊、兒童教材詩詞朗讀。不適用真人實拍剪輯、需保真產品廣告。
