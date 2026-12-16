# Din 黏土定格｜場景範本：華麗走動版（室內派對）
# 一頁 = 一支場景腳本。複製這個檔，照原書那一頁改：場景、角色數量與顏色、誰走到哪、手勢、鏡頭。
# 算圖：python3 scene_template.py -- /tmp/p01/f_ 0:95 14 960 96
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
from clay_lib import *

NF = frames(96)          # 這頁幾格（12fps，96 格 = 8 秒）；配音多長就給多長，不要靠最後一格定住
T = NF / FPS
random.seed(11)
world((1, 0.9, 0.8), 0.35)

# 1. 場景：房間、窗外下雪、耶誕樹、燈串（背景要畫滿，不留白底）
room(windows=(-6, 6), NF=NF)
xtree(13, 4.5, s=1.1)
twinkle_tree(NF)
light_string([(-12 + k * 0.8, 6.6, 9.0 - 0.6 * math.sin(k * 0.55)) for k in range(31)], NF)
cyl((0, 1.0, 1.0), 3.2, 2.0, M['wood'], verts=64)              # 圓桌
cyl((0, 1.0, 2.05), 3.5, 0.15, M['cloth'], verts=64)          # 桌巾
cyl((0, 1.0, 2.6), 0.9, 1.0, M['cream'], verts=48)            # 蛋糕
for k in range(8):
    a = k / 8 * math.tau
    sphere((0.65 * math.cos(a), 1.0 + 0.65 * math.sin(a), 3.15), (0.12, 0.12, 0.12), M['red'], seg=12)
for x, c, rc in ((-13.5, 'red', 'yellow'), (-12, 'blue', 'white'), (14.5, 'purple', 'yellow')):
    present(x, 2.5, 1.1, c, rc)

# 2. 角色：數量、顏色、配件照原書；這裡用 5 個原創小角色＋2 個大人當示範
for name, hexc in (('peach', '#F4A98A'), ('mint', '#9FD8B8'), ('sky2', '#9CC3EC'),
                   ('lilac', '#C3A8E4'), ('butter', '#F6D57A'), ('nose', '#E9806A'),
                   ('bear', '#C99A6E')):
    add_color(name, hexc)
hats = hat_set()
bodies = ['peach', 'mint', 'butter', 'sky2', 'lilac']
kids = [round_buddy(0, 0, 0, hats[i], s=1.05, body=bodies[i], beak='nose', name=f'buddy{i}')
        for i in range(5)]
seat = [(-5.6, -2.4), (-2.8, -3.0), (0, -3.2), (2.8, -3.0), (5.6, -2.4)]   # 每隻至少隔 2.8，才不會黏在一起
for i, b in enumerate(kids):
    start = (-16 - i * 2.9, -3.0)
    keys = [(0, start[0], start[1], -90),                 # 從左邊走進來
            (4.2 - 0.15 * i, seat[i][0], seat[i][1], -90),
            (4.7 - 0.15 * i, seat[i][0], seat[i][1], 0)]  # 走到桌邊轉身面向鏡頭
    animate(b, NF, keys,
            hopf=bounce(5.2 + 0.1 * i, 0.45, 1.6, ph=i),  # 歡呼時跳
            armf=cheer(5.2 + 0.1 * i, ph=i), ph=i)
mom = grownup(-9.5, 1.8, 0, body='bear', sweater='pink', apron='cream')
dad = grownup(9.5, 1.8, 0, body='bear', sweater='blue')
animate(mom, NF, [(0, -9.5, 1.8, 20)], armf=cheer(5.4), hopf=bounce(5.4, 0.15, 1.2))
animate(dad, NF, [(0, 9.5, 1.8, -20)], armf=cheer(5.5), hopf=bounce(5.5, 0.15, 1.2))

# 3. 華麗感：彩帶、燈光、景深、鏡頭慢慢推進
confetti(NF, 80, -11, 11, -5, 4, 5.2)
std_lights()
point((0, 1.0, 5.0), 180)
camera([(0, (-5, -27, 8), (78, 0, -8), 28),
        (4.0, (0, -26, 7.2), (80, 0, 0), 28),
        (T, (1.2, -23, 6.6), (81, 0, 2), 30)],
       NF, focus=(0, -3, 2.5), fstop=4.0)
render(NF)
