# 程式碼生影片路線

不用 AI 影片生成，用程式一格一格把繪本畫面做出來、算出來。角色長相、數量、顏色每一格都一樣，不會跑掉。

先讀 [共通步驟＋注意事項](../shared/SKILL.md)，再選畫風：

| 畫風 | Skill | 工具 |
|---|---|---|
| Din 黏土定格（對應畫風 18） | [din-clay-stopmotion](din-clay-stopmotion/SKILL.md) | Blender＋Python（Cycles 算圖）、skia、ffmpeg |

![Din 黏土定格範例畫面](din-clay-stopmotion/example.jpg)

之後要加其他畫風，一個畫風一個資料夾：`SKILL.md`＋`lib/`（共用函式）＋`templates/`（場景範本）。
