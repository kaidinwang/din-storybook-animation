# Din 黏土定格｜程式碼路線共用函式庫（Blender + Python，Cycles 算圖）
# 用法（在場景腳本裡）：
#   import sys, os; sys.path.insert(0, 放這個檔的資料夾)
#   from clay_lib import *
# 場景腳本的指令列參數（Blender 會吃掉 -- 之前的參數）：
#   python3 scene.py -- 輸出前綴 起格:迄格 取樣數 寬度 總格數
#   例：python3 scene.py -- /tmp/p05/f_ 0:131 14 960 132
# 12fps 定格節奏；寬度 960 算完再放大到 1280x720 合成。
import bpy, math, sys, random
from math import radians as R
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
OUT=argv[0] if argv else '/tmp/clay_test_'
F0=int(argv[1].split(':')[0]) if len(argv)>1 else 0
F1=int(argv[1].split(':')[1]) if len(argv)>1 else 0
SAMPLES=int(argv[2]) if len(argv)>2 else 64
RESX=int(argv[3]) if len(argv)>3 else 1280
FPS=12
def frames(default):
    """場景總格數：指令列第 5 個參數，沒給就用 default（秒數×12）。"""
    return int(argv[4]) if len(argv)>4 else default
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
random.seed(7)
def hexc(h): h=h.lstrip('#'); return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))
# ---------- Din 黏土材質：霧面、指紋壓痕、手捏的輕微不平 ----------
def clay(name,col,rough=0.78,finger=0.45,sss=0.06,emit=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*hexc(col),1); b.inputs['Roughness'].default_value=rough
    b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(0.5,0.3,0.2); b.inputs['Subsurface Scale'].default_value=0.04
    if emit: b.inputs['Emission Color'].default_value=(*hexc(emit[0]),1); b.inputs['Emission Strength'].default_value=emit[1]
    tc=nt.nodes.new('ShaderNodeTexCoord')
    # 指紋：扭曲的同心環
    w=nt.nodes.new('ShaderNodeTexWave'); w.wave_type='RINGS'; w.inputs['Scale'].default_value=55; w.inputs['Distortion'].default_value=9; w.inputs['Detail'].default_value=2
    nt.links.new(tc.outputs['Object'],w.inputs['Vector'])
    # 只在一些斑塊裡出現指紋
    mask=nt.nodes.new('ShaderNodeTexNoise'); mask.inputs['Scale'].default_value=2.2
    nt.links.new(tc.outputs['Object'],mask.inputs['Vector'])
    mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=0.52; mr.inputs['From Max'].default_value=0.62
    nt.links.new(mask.outputs['Fac'],mr.inputs['Value'])
    sub=nt.nodes.new('ShaderNodeMath'); sub.operation='SUBTRACT'; sub.inputs[1].default_value=0.5
    nt.links.new(w.outputs['Fac'],sub.inputs[0])
    mul=nt.nodes.new('ShaderNodeMath'); mul.operation='MULTIPLY'
    nt.links.new(sub.outputs[0],mul.inputs[0]); nt.links.new(mr.outputs['Result'],mul.inputs[1])
    # 手捏的大小凹凸
    n1=nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=7; n1.inputs['Detail'].default_value=4
    nt.links.new(tc.outputs['Object'],n1.inputs['Vector'])
    add=nt.nodes.new('ShaderNodeMath'); add.operation='MULTIPLY_ADD'; add.inputs[1].default_value=finger
    nt.links.new(mul.outputs[0],add.inputs[0]); nt.links.new(n1.outputs['Fac'],add.inputs[2])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.5; bp.inputs['Distance'].default_value=0.025
    nt.links.new(add.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
def stripes(name,c1,c2,scale=2.6):
    m=clay(name,c1); nt=m.node_tree; b=nt.nodes['Principled BSDF']
    tc=nt.nodes['Texture Coordinate']
    mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(R(20),0,0)
    nt.links.new(tc.outputs['Object'],mp.inputs['Vector'])
    w=nt.nodes.new('ShaderNodeTexWave'); w.wave_type='BANDS'; w.bands_direction='Z'; w.inputs['Scale'].default_value=scale; w.inputs['Distortion'].default_value=1.2
    nt.links.new(mp.outputs['Vector'],w.inputs['Vector'])
    ramp=nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation='CONSTANT'
    ramp.color_ramp.elements[0].color=(*hexc(c1),1); ramp.color_ramp.elements[1].position=0.5; ramp.color_ramp.elements[1].color=(*hexc(c2),1)
    nt.links.new(w.outputs['Fac'],ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'],b.inputs['Base Color'])
    return m
C=dict(yolk='#F3B04A',beak='#EE8A2E',mouth='#D7483F',eye='#3A2A22',cheek='#F08C78',white='#F4EEE2',cloth='#F7F2E8',
  wall='#E9D3B4',wall2='#D9BC98',floor='#B98A5E',wood='#9A6A43',dwood='#6E4A2E',green='#5E9A55',dgreen='#3F7A44',lgreen='#9CCB6A',
  red='#D8443A',yellow='#F2C84B',blue='#5B86C9',purple='#9C7CC9',cream='#FFF0D2',straw='#D93C36',brown='#8E5632',bread='#C98A4E',
  soda='#7CC77A',sky='#7FA7D6',snow='#FFFFFF',orange='#F09A3A',kiwi='#86B85A',choco='#6B4026',cheese='#F4D27A',silver='#C9C6BE',bottle='#3E5A33',pink='#EE8FA8')
M={k:clay(k,v) for k,v in C.items()}
M['eye'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=0.5
FL=clay('flame','#FFB040',emit=('#FF9A2E',8)); WIN=clay('win','#BFD6F0',emit=('#AFCBEB',1.2))
LIGHTS=[clay(f'bulb{i}',c,emit=(c,6)) for i,c in enumerate(['#FFD86B','#FF8A7A','#9FD0FF','#FFE9A8'])]
def add_color(name,hexcol):
    """新增或換掉一個黏土顏色，之後用 M[name] 取材質。"""
    C[name]=hexcol; M[name]=clay(name,hexcol); return M[name]
# ---------- helpers ----------
def lump(o,amt=0.025,sub=2):
    s=o.modifiers.new('s','SUBSURF'); s.levels=sub; s.render_levels=sub
    t=bpy.data.textures.new('t'+o.name,'CLOUDS'); t.noise_scale=0.35+random.random()*0.2
    d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=amt; d.texture_coords='OBJECT'
def sphere(loc,scale,mat,parent=None,rot=(0,0,0),seg=32,lp=0.02):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,location=loc,rotation=rot)
    o=bpy.context.object; o.scale=scale; o.data.materials.append(mat); bpy.ops.object.shade_smooth()
    if lp: lump(o,lp*min(scale),1)
    if parent: o.parent=parent
    return o
def cone(loc,r1,r2,depth,mat,rot=(0,0,0),parent=None,verts=40):
    bpy.ops.mesh.primitive_cone_add(vertices=verts,radius1=r1,radius2=r2,depth=depth,location=loc,rotation=rot)
    o=bpy.context.object; o.data.materials.append(mat); bpy.ops.object.shade_smooth()
    b=o.modifiers.new('b','BEVEL'); b.width=min(r1,depth)*0.12; b.segments=3
    if parent: o.parent=parent
    return o
def cyl(loc,r,depth,mat,parent=None,verts=48,rot=(0,0,0),bev=0.12):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=depth,location=loc,rotation=rot)
    o=bpy.context.object; o.data.materials.append(mat); bpy.ops.object.shade_smooth()
    b=o.modifiers.new('b','BEVEL'); b.width=min(r,depth)*bev; b.segments=4; b.limit_method='ANGLE'
    if parent: o.parent=parent
    return o
def box(loc,size,mat,rot=(0,0,0),bev=0.06,parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=size; o.data.materials.append(mat)
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=4
    if parent: o.parent=parent
    return o
def empty(loc,name='e',parent=None):
    o=bpy.data.objects.new(name,None); sc.collection.objects.link(o); o.location=loc
    if parent: o.parent=parent
    return o
ARMS={}; FEET={}
LIGHTS2=[]
def smooth(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def lerp(a,b,u): return a+(b-a)*u
# ---------- 角色：圓胖黏土角色（Din 風格的基本型，臉、配件、顏色都可換） ----------
# 每本書的角色照原書的數量、顏色、配件設定；這裡只提供圓胖黏土的做法。
# hat: 材質（派對尖帽）/ ('knit',材質) 毛線帽 / ('night',材質) 睡帽 / None；scarf: 材質或 None
# eyes: 'closed' 短粗斜線閉眼笑 / 'dot' 圓點眼
def round_buddy(x,y,z,hat=None,s=1.05,turn=0,mouth=0.8,scarf=None,body='yolk',beak='beak',eyes='closed',name='buddy'):
    root=empty((x,y,z),name); root.scale=(s,s,s); root.rotation_euler=(0,0,turn)
    BX,BY,BZ,CZ=1.48,1.32,1.30,1.25
    sphere((0,0,CZ),(BX,BY,BZ),M[body],parent=root,seg=56,lp=0.03)
    sphere((0,-0.1,0.42),(1.30,1.15,0.55),M[body],parent=root,seg=40,lp=0.03)
    FY=-BY
    for sx in (-1,1):
        if eyes=='dot': sphere((sx*0.46,FY*0.93,CZ+0.36),(0.11,0.06,0.13),M['eye'],parent=root,seg=20,lp=0)
        else: sphere((sx*0.46,FY*0.93,CZ+0.36),(0.19,0.055,0.05),M['eye'],parent=root,rot=(0,R(sx*10),0),seg=20,lp=0)
        sphere((sx*0.86,FY*0.78,CZ+0.02),(0.21,0.06,0.13),M['cheek'],parent=root,seg=20,lp=0)
    sphere((0,FY-0.06,CZ+0.06),(0.50,0.30,0.27),M[beak],parent=root,seg=32,lp=0.03)
    sphere((0,FY-0.24,CZ-0.10-0.03*mouth),(0.31,0.08,0.08+0.11*mouth),M['mouth'],parent=root,seg=24,lp=0)
    sphere((0,FY-0.10,CZ-0.24-0.08*mouth),(0.40,0.24,0.13),M[beak],parent=root,seg=24,lp=0.03)
    ARMS[root.name]=[]; FEET[root.name]=[]
    for sx in (-1,1):
        fp=empty((sx*0.5,-0.35,0.05),'foot',parent=root); FEET[root.name].append(fp)
        sphere((0,-0.15,0),(0.3,0.42,0.1),M[beak],parent=fp,seg=20,lp=0.02)
    for sx in (-1,1):
        piv=empty((sx*1.30,-0.05,CZ+0.25),'arm',parent=root); piv.rotation_euler=(0,sx*R(-35),0); ARMS[root.name].append(piv)
        sphere((0,0,-0.50),(0.30,0.24,0.58),M[body],parent=piv,seg=28,lp=0.03)
        sphere((0,0,-1.00),(0.27,0.22,0.24),M[body],parent=piv,seg=20,lp=0.03)
    if hat is None: pass
    elif isinstance(hat,tuple) and hat[0]=='knit':
        sphere((0,0.12,CZ+BZ*0.86),(1.08,1.0,0.72),hat[1],parent=root,seg=40,lp=0.02)
        torus((0,0.04,CZ+BZ*0.68),1.02,0.17,M['white'],parent=root,scale=(1.08,1.0,1.0))
        sphere((0,0.12,CZ+BZ+0.74),(0.32,0.32,0.3),M['white'],parent=root,seg=20,lp=0.08)
    elif isinstance(hat,tuple) and hat[0]=='night':
        cone((0.25,0.1,CZ+BZ+0.25),0.95,0.06,1.5,hat[1],rot=(R(-8),R(28),0),parent=root)
        torus((0,0.05,CZ+BZ*0.55),0.95,0.17,M['white'],parent=root)
        sphere((0.92,0.12,CZ+BZ+0.75),(0.2,0.2,0.2),M['white'],parent=root,seg=16,lp=0.06)
    else:
        cone((0.06,0,CZ+BZ+0.42),0.58,0.04,1.15,hat,rot=(R(-6),R(9),0),parent=root)
        sphere((0.16,0.02,CZ+BZ+1.0),(0.13,0.13,0.13),M['white'],parent=root,seg=20)
    if scarf is not None:
        torus((0,0,CZ-0.55),1.25,0.24,scarf,parent=root,scale=(1.12,1.02,0.9))
        sphere((0.62,-1.25,CZ-0.95),(0.26,0.12,0.42),scarf,parent=root,rot=(0,R(-12),0),seg=18)
    return root
def torus(loc,R1,r2,mat,parent=None,rot=(0,0,0),scale=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R1,minor_radius=r2,location=loc,rotation=rot,major_segments=48,minor_segments=16)
    o=bpy.context.object; o.scale=scale; o.data.materials.append(mat); bpy.ops.object.shade_smooth(); lump(o,0.02,1)
    if parent: o.parent=parent
    return o
def happy_face(root,CZ,FY,scale=1.0,beak='yellow'):
    for sx in (-1,1):
        sphere((sx*0.42*scale,FY*0.95,CZ+0.42*scale),(0.17*scale,0.05,0.045*scale),M['eye'],parent=root,rot=(0,R(sx*-14),0),seg=20,lp=0)
        sphere((sx*0.78*scale,FY*0.82,CZ+0.08*scale),(0.19*scale,0.06,0.12*scale),M['cheek'],parent=root,seg=20,lp=0)
    sphere((0,FY-0.05,CZ+0.12*scale),(0.30*scale,0.20,0.15*scale),M[beak],parent=root,seg=24,lp=0.02)
    sphere((0,FY-0.15,CZ-0.02*scale),(0.18*scale,0.06,0.10*scale),M['mouth'],parent=root,seg=20,lp=0)
    sphere((0,FY-0.06,CZ-0.10*scale),(0.24*scale,0.16,0.08*scale),M[beak],parent=root,seg=20,lp=0.02)
def raised_arms(root,CZ,BX,body='white'):
    for sx in (-1,1):
        piv=empty((sx*(BX-0.15),-0.05,CZ+0.2),'arm',parent=root); piv.rotation_euler=(0,sx*R(-25),0)
        ARMS.setdefault(root.name,[]).append(piv)
        sphere((0,0,-0.6),(0.32,0.26,0.7),M[body],parent=piv,seg=28,lp=0.03)
        sphere((0,0,-1.2),(0.3,0.25,0.28),M[body],parent=piv,seg=20,lp=0.03)
def basket(parent,loc,s=1.0,fill=('bread','red','orange')):
    b=empty(loc,'basket',parent=parent)
    cyl((0,0,0),0.75*s,0.75*s,M['wood'],parent=b,verts=32)
    torus((0,0,0.85*s),0.72*s,0.06*s,M['dwood'],parent=b,rot=(R(90),0,0),scale=(1,1,1.1))
    for k,c in enumerate(fill): sphere((-0.3*s+0.3*s*k,0,0.45*s),(0.28*s,0.26*s,0.22*s),M[c],parent=b,seg=16)
    return b
# 大人角色（爸爸、媽媽、老師…）：比小角色高大的圓胖身體；頭巾、雞冠、毛衣、圍裙都是選配
# headwrap: 頭巾顏色鍵；comb: 雞冠顏色鍵；sweater: 毛衣顏色鍵；holding: 'basket' / 'bag' / None
def grownup(x,y,z,s=1.36,turn=0,body='white',headwrap=None,comb=None,sweater=None,apron=None,holding=None,name='grownup'):
    root=empty((x,y,z),name); root.scale=(s,s,s); root.rotation_euler=(0,0,turn)
    BX,BY,BZ,CZ=1.6,1.4,1.8,2.0
    sphere((0,0,CZ-0.15),(BX,BY,BZ),M[body],parent=root,seg=56,lp=0.03)
    face_z=CZ+0.5
    if headwrap:
        sphere((0,0.12,CZ+0.55),(BX*0.98,BY*0.98,1.2),M[headwrap],parent=root,seg=48,lp=0.03)
        sphere((0,-BY*0.72,CZ+0.35),(1.0,0.5,0.95),M[body],parent=root,seg=40,lp=0.02)
        for sx in (-1,1): sphere((sx*0.28,-BY*0.92,CZ-0.55),(0.26,0.14,0.16),M[headwrap],parent=root,rot=(0,R(sx*30),0),seg=20)
        face_z=CZ+0.3
    if comb:
        for dy,dz,r in ((-0.55,0.15,0.32),(-0.15,0.35,0.4),(0.3,0.3,0.38),(0.65,0.05,0.3)):
            sphere((0,dy,CZ+BZ-0.15+dz),(0.22,r,r),M[comb],parent=root,seg=24)
        face_z=CZ+0.75
    if sweater: sphere((0,0,CZ-0.75),(BX*1.03,BY*1.03,1.2),M[sweater],parent=root,seg=48,lp=0.03)
    if apron: sphere((0,-0.55,CZ-1.0),(1.2,0.95,1.05),M[apron],parent=root,seg=40,lp=0.02)
    happy_face(root,face_z,-BY*0.95-0.08,1.0)
    raised_arms(root,CZ-0.2,BX,body)
    FEET[root.name]=[]
    for sx in (-1,1):
        fp=empty((sx*0.6,-0.4,0.0),'foot',parent=root); FEET[root.name].append(fp)
        sphere((0,-0.2,0.05),(0.36,0.5,0.12),M['yellow'],parent=fp,seg=20,lp=0.02)
    if holding=='basket': basket(ARMS[root.name][1],(0,-0.1,-1.55),0.9)
    if holding=='bag':
        b=empty((0,-0.1,-1.45),'bag',parent=ARMS[root.name][0])
        box((0,0,-0.55),(1.1,0.55,0.95),M['brown'],parent=b,bev=0.1)
        torus((0,0,0.02),0.3,0.06,M['dwood'],parent=b,rot=(R(90),0,0))
    return root
# 條紋帽／條紋圍巾材質
def hat_set(colors=('#D8443A','#4F9A4E','#4C78C4','#9070C4','#EBB52E'),base='#FBF4EA'):
    return [stripes(f'hat{i}',base,c) for i,c in enumerate(colors)]
def buddies(xs,y,z=0,hats=None,hat_kind='party',scarf=None,s=1.05,turn=0,ys=None,**kw):
    """一排圓胖小角色。hats：每隻一個材質（用 hat_set 做），顏色照原書。"""
    out=[]
    for i,x in enumerate(xs):
        h=None
        if hats: h=hats[i] if hat_kind=='party' else (hat_kind,hats[i])
        out.append(round_buddy(x,(ys[i] if ys else y),z,h,s,turn,scarf=scarf,name=f'buddy{i}',**kw))
    return out
# ---------- 動作：走路（側身、搖擺、腳抬起、手前後擺）、轉身、跳、手勢 ----------
# keys: [(t,x,y,face_deg)]，位置在兩個 key 之間走，朝向在每段開始 0.4 秒內轉過去
def animate(root,NF,keys,z=0,zf=None,armf=None,hopf=None,leanf=None,ph=0,stepk=2.0,bob=0.16,rockdeg=8,fps=12):
    arms=ARMS.get(root.name,[]); feet=FEET.get(root.name,[])
    def at(t):
        if t<=keys[0][0]: return keys[0][1],keys[0][2],keys[0][3]
        for i in range(len(keys)-1):
            a,b=keys[i],keys[i+1]
            if a[0]<=t<=b[0]:
                u=(t-a[0])/max(1e-6,b[0]-a[0]); u=0.8*u+0.2*smooth(u)
                fu=smooth((t-a[0])/0.4)
                return lerp(a[1],b[1],u),lerp(a[2],b[2],u),lerp(a[3],b[3],fu)
        return keys[-1][1],keys[-1][2],keys[-1][3]
    phase=ph; prev=at(0)
    for f in range(NF):
        t=f/fps; x,y,fd=at(t)
        d=math.hypot(x-prev[0],y-prev[1]); prev=(x,y,fd)
        walking=d*fps>0.4
        phase+=d*stepk
        wk=1.0 if walking else 0.0
        zz=(zf(t,x,y) if zf else z)+bob*abs(math.sin(phase))*wk+(hopf(t) if hopf else 0)
        lx,ly=(leanf(t) if leanf else (0,0))
        root.location=(x,y,zz); root.rotation_euler=(R(lx),R(rockdeg)*math.sin(phase)*wk+R(ly),R(fd))
        root.keyframe_insert('location',frame=f); root.keyframe_insert('rotation_euler',frame=f)
        for j,p in enumerate(arms):
            sx=-1 if j==0 else 1
            res=armf(t,j) if armf else None
            if res is None: ax,a=R(18)*math.sin(phase+(0 if j==0 else math.pi))*wk,35
            else: ax,a=R(res[0]),res[1]
            p.rotation_euler=(ax,sx*(-R(a)),0); p.keyframe_insert('rotation_euler',frame=f)
        for j,fp in enumerate(feet):
            lift=0.18*max(0,math.sin(phase+(0 if j==0 else math.pi)))*wk
            fp.delta_location=(0,0,lift); fp.keyframe_insert('delta_location',frame=f)
# 手勢小工具：回傳 armf
def cheer(t0,ph=0,up=150,down=35,ramp=0.35):
    def f(t,j):
        if t<t0-0.01: return None
        k=smooth((t-t0)/ramp); w=14*math.sin((t-t0)*2*math.pi*1.3+ph+j)
        return (0,down+(up-down)*k+w*k)
    return f
def pray(t0,t1=1e9,ramp=0.4):
    def f(t,j):
        if t<t0 or t>t1+ramp: return None
        k=smooth((t-t0)/ramp)*(1-smooth((t-t1)/ramp))
        return (-75*k+3*math.sin(t*3)*k,35-55*k)
    return f
def chain(*fs):
    def f(t,j):
        r=None
        for g in fs:
            v=g(t,j)
            if v is not None: r=v
        return r
    return f
def bounce(t0,amp=0.3,freq=1.6,ph=0,t1=1e9):
    return lambda t: amp*max(0,math.sin((t-t0)*2*math.pi*freq+ph)) if t0<=t<=t1 else 0
# ---------- 場景元件 ----------
def poinsettia(x,y,z,s=1):
    cyl((x,y,z-0.4*s),0.45*s,0.6*s,M['wood'])
    for k in range(7):
        a=k/7*math.tau; sphere((x+0.45*s*math.cos(a),y+0.3*s*math.sin(a),z+0.12*s),(0.32*s,0.14*s,0.07*s),M['red'],rot=(0,0,a),seg=16)
    for k in range(5):
        a=k/5*math.tau+0.3; sphere((x+0.7*s*math.cos(a),y+0.45*s*math.sin(a),z-0.05*s),(0.3*s,0.12*s,0.06*s),M['dgreen'],rot=(0,0,a),seg=16)
    sphere((x,y,z+0.18*s),(0.1*s,0.1*s,0.08*s),M['yellow'],seg=12,lp=0)
def present(x,y,sz,c,rc,rz=0,z0=0):
    b=box((x,y,z0+sz/2),(sz,sz*0.9,sz),M[c],rot=(0,0,rz),bev=0.06)
    box((x,y,z0+sz/2),(sz*1.02,0.14,sz*1.02),M[rc],rot=(0,0,rz),bev=0.02); box((x,y,z0+sz/2),(0.14,sz*0.92,sz*1.02),M[rc],rot=(0,0,rz),bev=0.02)
    for sx in (-1,1): sphere((x+sx*0.18,y,z0+sz+0.1),(0.22,0.1,0.14),M[rc],rot=(0,R(sx*25),rz),seg=16)
    return b
TREEBULBS=[]
def xtree(TX,TY,s=1.0,z0=0,star=True,lights=True):
    for r,zz in ((2.0,1.4),(1.6,2.8),(1.15,4.0),(0.7,5.0)): cone((TX,TY,z0+zz*s),r*s,0.1*s,1.9*s,M['dgreen'],verts=28)
    for k in range(26):
        a=k*2.2; zz=0.9+k*0.17; rr=1.95-k*0.065
        mat=[M['red'],M['yellow'],M['blue'],M['white']][k%4] if (k%3 or not lights) else None
        if mat is None:
            mat=clay('tb',BULB[k%6],emit=(BULB[k%6],5)); TREEBULBS.append((mat,random.random()*6.28))
        sphere((TX+rr*s*math.cos(a),TY+rr*s*math.sin(a)*0.55-0.5*s,z0+zz*s),(0.14*s,0.14*s,0.14*s),mat,seg=14,lp=0)
    if star:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=0.42*s,location=(TX,TY,z0+6.05*s)); st=bpy.context.object; st.data.materials.append(clay('star','#F5C842',emit=('#F5C842',2)))
    cyl((TX,TY,z0+0.3*s),0.6*s,0.6*s,M['red'])
BULB=['#FFD86B','#FF7F6E','#8FC8FF','#FFE9A8','#9BE38F','#F5A6E0']
def twinkle_mat(col,base,amp,ph,speed,NF):
    m=clay('tw',col,emit=(col,base)); b=m.node_tree.nodes['Principled BSDF']
    for f in range(NF):
        t=f/12; b.inputs['Emission Strength'].default_value=base+amp*(0.5+0.5*math.sin(t*speed+ph)); b.inputs['Emission Strength'].keyframe_insert('default_value',frame=f)
    return m
def twinkle_tree(NF):
    for m,ph in TREEBULBS:
        b=m.node_tree.nodes['Principled BSDF']
        for f in range(NF):
            b.inputs['Emission Strength'].default_value=2+7*(0.5+0.5*math.sin(f/12*5+ph)); b.inputs['Emission Strength'].keyframe_insert('default_value',frame=f)
def light_string(points,NF,size=0.15):
    for k,(x,y,z) in enumerate(points):
        sphere((x,y,z),(size,size,size*1.2),twinkle_mat(BULB[k%6],2,9,random.random()*6.28,4+random.random()*3,NF),seg=12,lp=0)
def snowfall(NF,n,x0,x1,y0,y1,ztop,zbot,size=0.09,speed=(0.5,0.9),mat=None):
    for k in range(n):
        xx=random.uniform(x0,x1); yy=random.uniform(y0,y1); ph=random.random(); sp=random.uniform(*speed)
        o=sphere((xx,yy,ztop),(size,size,size),mat or M['snow'],seg=10,lp=0)
        H=ztop-zbot
        for f in range(NF):
            t=f/12; zz=ztop-((t*sp/H*4+ph)%1.0)*H
            o.location=(xx+0.15*math.sin(t*1.5+ph*6),yy,zz); o.keyframe_insert('location',frame=f)
def confetti(NF,n,x0,x1,y0,y1,ts,rest=lambda x,y:0.03,zr=(9,12)):
    PAL=['red','yellow','blue','green','purple','pink','orange','white']
    for k in range(n):
        x=random.uniform(x0,x1); y=random.uniform(y0,y1); t0=ts+random.random()*0.9; z0=random.uniform(*zr)
        v=random.uniform(2.0,3.2); sw=random.uniform(0.2,0.5); ph=random.random()*6.28; spin=random.uniform(4,9)
        o=cyl((0,0,0),0.13,0.025,M[PAL[k%8]],verts=12,bev=0.3) if k%3==0 else box((0,0,0),(0.26,0.12,0.025),M[PAL[k%8]],bev=0.008)
        rh=rest(x,y)
        for f in range(NF):
            t=f/12
            if t<t0: loc=(x,y,60); rot=(0,0,0)
            else:
                dt=t-t0; z=z0-v*dt
                if z<=rh: z=rh; dt=(z0-rh)/v
                loc=(x+sw*math.sin(dt*3+ph),y,z); rot=(dt*spin+ph,dt*spin*0.7,ph)
            o.location=loc; o.rotation_euler=rot; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
def room(wallcol='wall',windows=(-2.6,2.6),NF=96,snow=True,floorcol='floor',wy=7.2):
    bpy.ops.mesh.primitive_plane_add(size=90,location=(0,0,0)); f=bpy.context.object; f.data.materials.append(M[floorcol])
    box((0,wy,6),(50,0.4,14),M[wallcol],bev=0.02)
    box((0,wy-0.3,1.0),(50,0.3,2.0),M['wall2'],bev=0.05)
    for xx in windows:
        box((xx,wy-0.25,5.2),(3.0,0.1,3.2),WIN,bev=0.02)
        for dx,dz,sz in ((0,1.65,(3.4,0.35,0.3)),(0,-1.65,(3.6,0.5,0.35)),(-1.6,0,(0.3,0.35,3.6)),(1.6,0,(0.3,0.35,3.6)),(0,0,(0.16,0.3,3.2)),(0,0.1,(3.2,0.3,0.16))):
            box((xx+dx,wy-0.4,5.2+dz),sz,M['white'],bev=0.05)
        for k in range(3): cone((xx-0.9+k*0.9,wy-0.32,4.25),0.42,0.02,1.0,M['dgreen'],verts=16)
        if snow:
            for k in range(14):
                sx=xx+random.uniform(-1.25,1.25); ph=random.random(); sp=0.25+random.random()*0.2
                o=sphere((sx,wy-0.34,5.0),(0.07,0.03,0.07),M['snow'],seg=10,lp=0)
                for fr in range(NF):
                    t=fr/12; o.location=(sx+0.08*math.sin(t*2+ph*6),wy-0.34,6.6-((t*sp+ph)%1.0)*2.9); o.keyframe_insert('location',frame=fr)
def outdoor_snow(NF,skycol=(0.78,0.86,0.96),hills=True):
    bpy.ops.mesh.primitive_plane_add(size=160,location=(0,0,0)); f=bpy.context.object; f.data.materials.append(M['snow']); lump(f,0.0,0)
    if hills:
        for k in range(9):
            sphere((-40+k*10+random.uniform(-2,2),26+random.uniform(0,6),-3),(9+random.uniform(0,4),5,6+random.uniform(0,3)),M['snow'],seg=32,lp=0.02)
    for k in range(16):
        x=random.uniform(-34,34); y=random.uniform(14,30)
        s=random.uniform(0.9,1.6)
        for r,zz in ((1.6,1.6),(1.2,2.9),(0.75,4.0)): cone((x,y,zz*s),r*s,0.05,1.8*s,M['dgreen'],verts=20)
        sphere((x,y,4.7*s),(0.5*s,0.5*s,0.35*s),M['snow'],seg=16,lp=0)
    w=sc.world; w.node_tree.nodes['Background'].inputs['Color'].default_value=(*skycol,1)
def camera(keys,NF,focus=None,fstop=3.5,jitter=0.01):
    cam=bpy.data.cameras.new('cam'); co=bpy.data.objects.new('cam',cam); sc.collection.objects.link(co); sc.camera=co
    cam.dof.use_dof=fstop is not None
    if fstop: cam.dof.aperture_fstop=fstop
    def at(t):
        if t<=keys[0][0]: return keys[0][1:]
        for i in range(len(keys)-1):
            a,b=keys[i],keys[i+1]
            if a[0]<=t<=b[0]:
                u=smooth((t-a[0])/max(1e-6,b[0]-a[0]))
                return tuple(tuple(lerp(p,q,u) for p,q in zip(A,B)) if isinstance(A,tuple) else lerp(A,B,u) for A,B in zip(a[1:],b[1:]))
        return keys[-1][1:]
    for f in range(NF):
        t=f/12; loc,rot,lens=at(t)
        co.location=tuple(c+jitter*(random.random()-0.5) for c in loc); co.rotation_euler=(R(rot[0]),R(rot[1]),R(rot[2])); cam.lens=lens
        co.keyframe_insert('location',frame=f); co.keyframe_insert('rotation_euler',frame=f); cam.keyframe_insert('lens',frame=f)
        if focus and fstop:
            tgt=focus(t) if callable(focus) else focus
            cam.dof.focus_distance=math.dist(co.location,tgt); cam.dof.keyframe_insert('focus_distance',frame=f)
    return co,cam
def area(loc,rot,power,size,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.size=size; l.color=col
    o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
def point(loc,energy,col=(1,0.75,0.45),soft=1.5):
    l=bpy.data.lights.new('p','POINT'); l.energy=energy; l.color=col; l.shadow_soft_size=soft
    o=bpy.data.objects.new('p',l); sc.collection.objects.link(o); o.location=loc; return l
def std_lights(k=1.0):
    area((-7,-10,12),(R(48),0,R(-30)),2300*k,9,(1,0.9,0.78))
    area((8,-9,7),(R(62),0,R(42)),700*k,9,(0.85,0.9,1))
    area((0,3,14),(0,0,0),700*k,12,(1,0.95,0.88))
def world(col=(1,0.9,0.8),strength=0.35):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(*col,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=strength
world()
def render(NF):
    sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=SAMPLES; sc.cycles.use_denoising=True
    sc.render.resolution_x=RESX; sc.render.resolution_y=RESX*9//16; sc.view_settings.view_transform='Standard'
    sc.render.use_persistent_data=True
    sc.cycles.use_adaptive_sampling=True; sc.cycles.max_bounces=5; sc.cycles.diffuse_bounces=3; sc.cycles.glossy_bounces=2; sc.cycles.transmission_bounces=2; sc.cycles.transparent_max_bounces=4
    sc.render.fps=12; sc.frame_start=F0; sc.frame_end=min(F1,NF-1)
    sc.render.filepath=OUT; bpy.ops.render.render(animation=True); print('DONE',OUT)
# ---------- 戶外大樹（積雪） ----------
def big_tree(x,y,s=1.0):
    cyl((x,y,3.2*s),0.75*s,6.4*s,M['wood'],verts=24)
    sphere((x,y,7.6*s),(5.6*s,3.6*s,2.3*s),M['dgreen'],seg=48,lp=0.06)
    sphere((x+1.5*s,y-0.4*s,8.6*s),(3.8*s,2.8*s,1.6*s),M['green'],seg=40,lp=0.06)
    sphere((x,y,9.0*s),(5.0*s,3.2*s,1.0*s),M['snow'],seg=40,lp=0.08)
def wish_star(loc,NF,t0=0,col='#FFE9A8'):
    return sphere(loc,(0.12,0.12,0.12),twinkle_mat(col,3,12,random.random()*6,6,NF),seg=10,lp=0)
