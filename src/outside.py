from core import *
from atmosphere import glow_geo,mineral,directional
def radial_fins(g,light,C,r,z,num,col,spike):
    for i in range(num):
        phi=(i+.5)*tau/num
        with g.at(C,phi),light.at(C,phi):
            with g.at((r,0,z),pi/2),light.at((r,0,z),pi/2):
                g.tapered([(0,0,0,23,43,4),(0,0,4,22,37,4),(0,2,8,18,26,3),(0,7,11,13,15,2),(0,10,spike,3,5,.7)],col)
                g.tapered([(0,-12,2,12,30,1.6),(0,-7,6,11,20,1.8),(0,5,spike*.9,3,3,.7)],tint(col,1.17))
                for row in range(3):light.box((0,-12+row*1.5,4+row*2.2),(4-row*.7,.85,.68),(166,121,79))
def ring_system(col,m):
    g=Geo(col,m['hull'],'同心环 • Cyclopean tiers')
    l=Geo(col,m['lit'],'反应堆 • Radiant lattice')
    ctr=(0,447,0)
    # A stepped crater with an open southern sector
    g.cyl((0,447,-73),139,32,(36,42,47),96)
    g.ring((0,447,-73),288.5,298,32,(36,42,47),110,-.34*pi,1.34*pi)
    for r,z,w,h,c in [(405,-38,16,35,(32,39,45)),(379,-39,2.9,3,(37,62,76)),(326,-46,21,22,(34,37,42)),(301,-44,2.6,4,(55,40,33)),(260,-39,8,24,(46,46,52))]:
        g.ring((0,447,z),r,w,h,c,142,-.021,pi+.021)
    for i in range(56):
        a=-pi*.27+i*(pi*1.54/56)
        if a<-.034 or a>pi+.034:continue
        with g.at(ctr,a):
            g.box((402,0,-26),(37,6,45),(31,36,45),1.6)
            if i%7==0:
                g.tapered([(395,0,-40,43,26,5),(402,0,-8,22,17,3),(405,0,-.13,11,9,2),(406,0,5,5,5,1)],(36,44,50))
        if i%3==1:
            with l.at(ctr,a):
                l.box((387,0,-8),(2,2,2),(92,142,174))
    profile=[(102,-43),(104,-17),(111,-11),(122,-10),(131,-6),(145,-5),(158,1),(171,8),(187,9),(198,2),(202,1),(203,-4),(210,-11),(227,-23),(246,-30),(247,-38),(225,-55),(122,-52)]
    g.part('环井 • 斜石肩墙')
    for i in range(36):
        a=1.5*pi+i*tau/36; b=a+tau/36
        if i in (0,35):continue
        C=(29,46,62) if i%3 else (32,45,58)
        g.arc(ctr,profile,C,5,a+.002,b-.002)
        g.arc(ctr,[(124,-8),(149,-4),(164,3),(173,9.1),(183,9.1),(183,11.1),(174,11.1),(163,5.2),(149,-1.7),(124,-6.4)],(45,72,94),4,a+.005,b-.005)
        g.arc(ctr,[(188,9.2),(199,2.2),(210,-10.2),(221,-18),(221,-20),(196,-3),(186,7)],(20,30,41),5,a+.01,b-.01)
        if i%2:
            g.arc(ctr,[(158,1.5),(160,2.3),(160,3.6),(158,2.9)],(62,107,134),4,a+.018,b-.018)
        for j in range(4):
            t=a+(j+.5)*tau/144
            with g.at(ctr,t):
                g.box((232,0,-24),(8,2,4.2),(58,45,40))
        if i%3==2:
            with g.at(ctr,a+.055):
                g.box((176,0,11),(16,7,4),(38,58,68),1)
                g.box((172,0,14),(9,4,3),(38,63,79))
    g.part('环井 • 内环石阶')
    for i,(r,z,w,h,c) in enumerate([(115,-15,7,6,(94,112,118)),(103,-21,22,9,(69,88,95)),(91,-24,2,4,(163,177,163)),(74,-29,25,21,(101,125,131)),(61,-18,3,7,(130,150,150)),(47,-17,6,5,(192,204,198)),(34,-15,7,7,(123,156,165))]):
        g.ring((0,447,z),r,w,h,c,100)
    g.cyl((0,447,-36),100,15,(74,94,116),96)
    l.cyl((0,447,-19.31),53,4,(146,169,182),96)
    l.cyl((0,447,-17.63),20.,4.61,(166,191,202),80)
    l.ring((0,447,-13),56,1.76,1.81,(191,208,216),96)
    for i in range(24):
        a=i*tau/24
        with g.at(ctr,a),l.at(ctr,a):
            g.box((81,0,-17),(35,4.3,8),(110,118,121),1.3)
            g.tapered([(102,0,-27,13,9,1.5),(102,0,-9,8,6,1),(98,0,-4,6,5,.6)],(66,89,100))
            l.box((96.7,0,-7.5),(2,3.2,5),(174,206,219))
            if i%4==2:
                g.tapered([(59,0,-21,16,14,2),(56,0,-3,10,9,1),(58,0,4,6,5,1)],(57,73,88))
    g.part('环井 • 弧形剧场')
    # Sunken amphitheatre, inner lips and ivory radial markings
    for j in range(40):
        a0=j*tau/40
        if 24<=j<=35:continue
        g.arc(ctr,[(81,-17),(89,-4),(105,2),(114,7),(126,7),(132,3),(136,-19)],(83,97,102),7,a0+.003,a0+tau/40-.003)
        g.ring((0,447,6.8),115,2,2.4,(146,158,163),7,a0+.009,a0+tau/40-.008)
        if j%2==0:
            with g.at(ctr,a0):
                g.tapered([(104,0,-8,22,9,1),(111,0,6,12,6,1),(118,0,11,8,5,1)],(48,68,81))
        if j%4==1:
            with l.at(ctr,a0): l.box((109,0,5),(4,1.7,2),(189,207,207))
    g.finish();l.finish()
    rays=glow_geo(col,m['glow'],'日柱 • Energy bloom',[
      ((0,420,21),119,(56,54,51),(1.5,1.32,1.18)),
      ((0,428,40),108,(66,65,63),(1,.89,1.31)),
      ((0,441,37),106,(67,67,71),(3.6,2.7,1.44)),
      ((0,391,39),74,(70,69,68),(1.16,.87,1.54)),
      ((0,315,12),70,(81,88,95),(.92,.99,.74))])
    rays.color[3]=.287
def horizon(col,m):
    from skyline import twin_arms
    twin_arms(col,m)

def sunwells(col,m):
    from foundry import build_foundry
    build_foundry(col,m)

def observatory(col,m):
    from meridian import observatories
    observatories(col,m)

def ramparts(col,m):
    g=Geo(col,m['hull'],'阶梯甬道 • Radial service decks')
    l=Geo(col,m['lit'],'灯窗 • Service lights')
    gl=[]
    for sign in (-1,1):
        with g.at(scale=(sign,1,1)),l.at(scale=(sign,1,1)):
            g.part(('西' if sign<0 else '东')+'斜街 • 下基座')
            l.part(('西' if sign<0 else '东')+'斜街 • 街灯')
            # tall side shoulders of the outer city
            g.prism([(27,11),(330,11),(407,45),(362,136),(187,148),(155,204),(145,297),(28,303)],-145,-68,(27,32,38))
            g.prism([(35,12),(307,12),(293,53),(188,105),(142,164),(118,236),(46,244)],-47,-35,(28,31,32))

            # Expanded raised gallery in streets.py
            for _ in range(30):rand(.84,1.09)
            g.part(('西' if sign<0 else '东')+'斜街 • 旧路面')
            # Broken cutaway paving covered in subtle panel lines
            for i in range(9):
                for j in range(10):
                    x=53+18.3*i;y=26+20.35*j
                    if x>222-y*.61:continue
                    g.box((x,y,-34.70),(18.12,20.2,.75),tint((33,34,35),rand(.83,1.15)),.17)
                    if j%4==1:g.box((x+6,y,-34.17),(.43,20,.45),(22,22,24))
            for n in range(3):
                width=1.04 if n!=1 else 4.6
                line=[(65+n*5,201,-33.75),(71+n*5,151,-33.75),(88+n*5,121,-33.75),(146+n*5,81,-33.75),(195+n*5,71,-33.75)]
                for p,q in zip(line,line[1:]):g.beam(p,q,width,1.4,(20,23,26),.22)
            for x,y in [(79,63),(138,47),(149,49),(204,19),(174,37)]:
                g.box((x,y,-33),(12,9,3),(31,30,29),.68)
                g.box((x,y-1,-30.5),(7,4,2),(19,21,24),.23)
                h=7 if x==79 else 4.7
                for j in ([-1,1] if x!=79 else [0]):
                    g.cyl((x+j*5,y,-33+h*.5),.45,h,(31,26,21),8)
                    l.orb((x+j*5,y,-33+h),1.033 if x==79 else .698,(159,99,54),8,4)
                gl.append(((x*sign,y,-33),14,(61,32,16),(1.4,1,1)))
            for k in range(64):
                x=rand(67,210);y=rand(22,174)
                if x>201-y*.62:continue
                g.box((x,y,-34.12),(rand(.6,4),rand(.5,2.2),rand(.7,2.73)),pick([(27,32,33),(25,27,32),(41,37,35)]))
            g.part(('西' if sign<0 else '东')+'斜街 • 石梁承台')
            # Flared plinths between exterior and core
            g.prism([(28,168),(56,175),(89,204),(143,218),(173,275),(203,350),(102,396),(32,378)],-62,-24,(26,39,54))
            for i in range(10):
                x=50+i*12
                yy=185+i*7
                g.tapered([(x,yy,-37,22,77,2),(x,yy+9,-24,21,56,3),(x,yy+20,-22+i*.48,17,35,2)],tint((27,43,59),rand(.84,1.22)))
                g.box((x,yy+23,-20+i*.48),(12,20,3),(30,48,64),.65)
                if i%3==0:
                    for j in range(3):l.box((x+j*1.2,yy-6,-23),(.8,.5,1.7),(111,87,61))
            g.tapered([(54,226,-28,44,97,2),(50,249,-14,34,79,3),(51,286,1,21,51,2),(56,326,7,15,22,2)],(33,58,79))
            for j in range(3):
                g.beam((38+6*j,171,-14),(37+6*j,318,5),4.9,5,(25,47,70),.45)
    g.finish();l.finish()
    glow_geo(col,m['glow'],'点灯 • Reflections',gl)


def frontwall(col,m):
    g=Geo(col,m['well'],'外城垛 • Fluted buttresses')
    h=Geo(col,m['hull'],'堞台 • Layered parapets')
    l=Geo(col,m['lit'],'暗灯 • Raking light')
    for sign in (-1,1):
        with g.at(scale=(sign,1,1)),h.at(scale=(sign,1,1)),l.at(scale=(sign,1,1)):
            g.part(('西' if sign<0 else '东')+'城 • 大门座')
            # Deep entrance gate with paired red inset slabs
            g.prism([(32,2),(56,2),(56,23),(36,29),(26,28),(26,8)],-353,-21,(12,18,25))
            g.prism([(47,6),(354,6),(435,28),(457,39),(50,30)],-370,-24,(16,22,28))
            g.box((49,7.4,-154),(24,20,218),(15,21,28),1.5)
            g.box((40,9,-175),(12,26,237),(17,27,33),1.4)
            g.part(('西' if sign<0 else '东')+'城 • 竖肋')
            for j in range(5):
                g.box((48+j*3.7,.6,-143),(2.47,19,169),(15,24,31),.44)
            # projecting fins, bracket courses and barrier
            for j in range(9):
                x=80+j*58
                if j%3==0:
                    h.part(('西' if sign<0 else '东')+f'城 • 檐口 {j//3+1}')
                    g.part(('西' if sign<0 else '东')+f'城 • 堡墙 {j//3+1}')
                h.box((x,14,-25),(58.1,18,11),(20,26,30),.5)
                h.box((x,14,-20.7),(58.2,19,2.7),(29,34,37),.4)
                h.box((x,7,-23),(58.1,6,1.5),(17,21,29))
                h.box((x,4,-33),(58.1,3.6,13),(16,24,31),.3)
                h.box((x,3.7,-40),(58.1,6.2,2.1),(21,31,39))
                h.box((x,2.2,-28),(56,.48,.42),(50,46,42))
                h.box((x,8.7,-19.11),(58.3,8,2.3),(27,35,39))
                h.box((x,11.5,-17.9),(58.3,1.6,2),(14,19,22))
                g.tapered([(x,18,-350,59,37,3),(x,18,-58,58,37,3),(x,8,-40,58,21,3)],(12,18,24))
                for j2 in (-1,1):
                    g.box((x+22*j2,-.4,-190),(8.4,8.4,292),(14,21,28),.7)
                    g.box((x+17*j2,-1.4,-189),(1.6,4,294),(20,26,32),.35)
                g.prism([(x-16,-49),(x+16,-49),(x+16,-277),(x,-301),(x-16,-277)],-1.1,-2.2,(11,18,24),'Y')
                g.box((x,0,-45),(45,7,9),(20,27,31),1)
                if j%2==1 and j>6:
                    g.box((x-15,8,-30),(18,29,38),(20,25,30),1)
                    g.box((x-15,5,-11),(16,22,4),(24,29,32),.6)
                    g.tapered([(x-15,7,-9,13,14,1),(x-15,7,-2,4,6,.7),(x-15,7,.3,8,8,1)],(21,26,32))
            g.part(('西' if sign<0 else '东')+'城 • 边界塔')
            g.box((208,6,-67),(34,41,134),(14,21,28),1.4)
            g.box((208,4,-2),(33,37,4),(22,34,46),.62)
            g.box((208,-14,-17),(18,6,29),(20,23,30),.36)
            # The raised tower has its own recessed light channel.
    h.finish();g.finish();l.finish()
    from gatehouse import gatehouse
    gatehouse(col,m)
def build_outer(col,m):
    ring_system(coll('01.1  环台与能源井',col),m)
    from crown import diadem
    diadem(coll('01.11  宝冠与双翼',col),m)
    horizon(coll('01.2  远侧外环',col),m)
    sunwells(coll('01.3  双炉区',col),m)
    observatory(coll('01.4  天文塔',col),m)
    ramparts(coll('01.5  工业街区',col),m)
    frontwall(coll('01.6  门楼',col),m)
    from streets import build_streets
    build_streets(coll('01.12  铸造厂街与天桥',col),m)
    sculpted_wings(coll('01.7  翼墙',col),m)
    haze_ribs(coll('01.8  天光',col),m)
    silver_lance(coll('01.9  中枢',col),m)
    far_contours(coll('01.10  环港远景',col),m)
    from northquay import build_quay,settle
    build_quay(coll('01.13  落霞环廊与引航塔',col),m)
    settle(col)


def sculpted_wings(col,m):
    # Flying buttresses on the radiating walls. Taper rail sections to an ivory point.
    G=Geo(col,m['hull'],'玄钢鳍片 • Spandrels')
    L=Geo(col,m['lit'],'鳍片舷窗 • Gallery lights')
    W=Geo(col,m['well'],'低檐 • Gate machinery')
    haze=[]
    for sign in (-1,1):
        with G.at(scale=(sign,1,1)),L.at(scale=(sign,1,1)),W.at(scale=(sign,1,1)):
            G.part(('西' if sign<0 else '东')+'外壁 • 垂帘')
            # Dark shield-like shell sweeping down the side of the illuminated bowl
            for i in range(2):
                rings=[]
                for t in np.linspace(0,1,39):
                    a=-1.315+1.28*t
                    r=184+i*18
                    x=r*cos(a);y=447+r*sin(a)
                    z=5.5+13.5*t**3.62+5.9*(1-t)**4.2-4.42*i
                    rings.append([(x+k*cos(a),y+k*sin(a),z+v) for k,v in [(-8,-25),(-8,.4),(-5,1.3),(0,1),(6,-2),(12,-9),(22,-18.5),(22,-40)]])
                G.loft(rings,[(23,46,69),(24,29,42)][i])
                for k in range(2,37):
                    p=rings[k][3];q=rings[k+1][3]
                    if i==0:G.beam(p,q,6.8,1.5,(36,68,87),.29)
                    if k%4==1:
                        G.beam(rings[k][4],rings[k][6],4.35,2.42,(26,36,51),.34)
                        if i==1:
                            for a in range(5):
                                xx,yy,zz=rings[k][5]
                                L.box((xx+a*1.3,yy-3.2,zz-4),(.64,.83,1.85),(107,70,49))
                    if i==1 and k in (11,19,29):
                        x0,y0,z0=rings[k][5]
                        L.box((x0+8,y0-8,z0-8),(5.6,2.3,1.6),(171,121,75))
                        haze.append(((sign*(x0+8),y0-8,z0-8),14,(72,36,15),(1,1,.63)))
            G.part(("西" if sign<0 else "东")+"外壁 • 巷桥支座")
            # Real supports under stepped tongues, panels and pilasters
            G.prism([(32,163),(79,164),(136,229),(163,285),(33,296)],-70,-30,(19,28,34))
            for t in range(8):
                G.box((80+t*8,173+t*5,-24.1),(8.76,24,20.6),(27,33,38),1.2)
            # outer blade reconnects to the near foreground and gradients into blue haze
            G.prism([(252,47),(528,63),(548,430),(390,425),(325,174)],-310,-68,(33,39,45))
            G.box((415,279,-82),(182,468,48),(42,48,51),10)
            G.arc((0,447,0),[(328,-60),(334,-35),(381,-33),(436,-32),(458,-16),(470,0),(512,0),(526,-62)],(30,36,42),52,-.18,.85)
            G.arc((0,447,0),[(402,-5),(415,3),(423,3),(431,-8),(431,-36),(400,-35)],(44,62,77),49,-.184,1.15)
            G.ring((0,447,2.3),421,3.4,4.9,(62,96,122),64,-.182,.78)
            for i in range(70):
                x=rand(421,533);y=rand(196,561)
                z=rand(-46,-37)
                sx,sy,sz=rand(5,19),rand(7,25),rand(10,19)
                G.box((x,y,z),(sx,sy,sz),(37,49,55),.71)
                G.tapered([(x,y,-79.,sx*1.31,sy*1.271,.931),(x,y,-56.21,sx*1.18,sy*1.11,.91),
                           (x,y,z-sz*.461,sx*.867,sy*.911,.823)],(28,37,46))
                G.box((x,y,z-sz*.451),(sx*1.134,sy*1.151,1.318),(36,44,52),.347)
            # along the string of small lights on the low deck
            for i in range(18):
                x=110+i*6.4;y=78-(i*.84)
                G.box((x,y,-34),(2.56,4.7,.6),(51,38,35))
                if i%4==1:G.box((x,y,-32.7),(4,6,2.1),(33,31,30),.32)
            for x,y in [(131,91),(140,193)]:
                G.tapered([(x,y,-35,45,40,4),(x,y,-31,36,33,4),(x,y,-28,18,24,3)],(23,27,31))
                G.ring((x,y,-27.8),9.6,2.1,.53,(36,37,41),24)
            for xx in [-1,1]:
                rr=[]
                for t in np.linspace(0,1,17):
                    x=105+26*t;y=81+9*t+xx*2;z=-28+28*t**2.8
                    rr.append([(x,y,z),(x+4,y,z-3.2),(x+6,y,z-7),(x-1,y,z-4)])
                G.loft(rr,(22,41,56))
                G.path([v[0] for v in rr],.41,(35,76,107),6)
            # additional gate-side spindle, rail caps and vertical flutes
            W.tapered([(30,13,-39,14,20,1.8),(31,14,-16,15,22,2),(31,13,-5,9.3,11,1.6),(31,13,-3,4,8,1)],(17,22,31))
            W.box((32,20,-20),(10.2,10.2,11.8),(20,26,37),1.14)
            for y in (21,30,38):
                W.box((33,y,-20.75),(15.5,2.67,3.9),(22,26,32),.31)
            # Flat casing above the dark slot, with a visible forged lip
            W.tapered([(35,44,-47,15,20,3),(35,40,-32,19,22,2),(35,40,-20,17,18,2),(35,42,-18,16,15,1)],(14,19,28))
            for k in range(7):
                W.box((30+k*2,38,-19.1),(1.25,6.63,1.48),(22,29,42),.15)
        haze.extend([((sign*267,272,-18),130,(48,36,31),(1.3,1.37,.53)),((sign*347,331,4),150,(51,63,72),(1.3,1.61,.62))])
    G.finish();L.finish();W.finish();glow_geo(col,m['glow'],'环带雾光 • Interstitial glow',haze)
def haze_ribs(col,m):
    g=Geo(col,m['glow'],'天穹光尘 • Volumetric spokes')
    for j in range(40):
        x=rand(-368,368)
        g.orb((x,rand(302,478),21),rand(65,129),tint((58,69,84),rand(.13,.43)),12,9,(rand(.057,.39),.42,rand(.54,1.22)))
    for x in [-301,-215,-148,-84,-37,-9,14,50,130,170,256,311]:
        g.orb((x,334,19),67,(19,28,35),12,8,(.19,.31,1.33))
    g.finish(True)


def silver_lance(col,m):
    # Diffuse, faceted core drifts into the night sky
    s=Shader('光之轴 • Spindle')
    x,y,z=s.split(s.pos())
    alpha=s.mul(s.smooth(z,119,10),s.inv(s.source('ShaderNodeNewGeometry','Backfacing')))
    alpha=s.mul(s.pow(alpha,2.4),s.smooth(z,-21,-2))
    pc=s.mix((202,203,205),(129,144,159),s.smooth(z,8,74))
    g=Geo(col,s.finish(pc,alpha,True,alpha=alpha),'白昼 • Plume')
    g.cyl((0,451,52),15.3,130,(221,231,237),64,17.92)
    g.finish()
    s=Shader('城心翼墙 • Lunar shields')
    x,y,z=s.split(s.pos())
    c=directional(s,mineral(s,s.pigment(),.86,.18),.58,.17,.42)
    a=s.mul(s.smooth(y,223,405),s.gauss(z,18,39))
    c=s.addv(c,s.scale((39,48,53),a))
    c=s.mix(c,(87,104,128),s.mul(s.smooth(s.dist(),390,980),.43))
    c=s.mix(c,(68,84,97),s.mul(s.smooth(s.abs(x),136,342),s.smooth(y,342,465)))
    g=Geo(col,s.finish(c),'塔翼 • Forged cowl')
    l=Geo(col,m['lit'],'弱光星簇 • Meridian')
    for side in [-1,1]:
        with g.at(scale=(side,1,1)), l.at(scale=(side,1,1)):
            g.part(('西' if side<0 else '东')+'界 • 靠港坡道')
            # Tall outer rampart returns the horizon under the scimitar wings
            g.arc((0,492,0),[(309,-70),(331,-13),(372,-6),(391,-8),(398,-2),(435,1),(452,-64)],(48,56,67),45,-.22,1.57)
            # Make the foreground penumbra continuous on the near side
            g.prism([(236,0),(514,0),(594,222),(342,192),(295,126)],-248,-79,(24,29,33))
    g.finish();l.finish()


def far_contours(col,m):
    s=Shader('远方 • Blue silhouettes')
    x,y,z=s.split(s.pos())
    c=directional(s,s.pigment(),.29,.08,.73)
    dist=s.smooth(s.dist(),555,945)
    c=s.mix(c,(75,93,108),s.mul(dist,.67))
    c=s.mix(c,(61,77,86),s.mul(s.smooth(z,31,82),.82))
    c=s.mix(c,(69,88,104),s.mul(s.smooth(z,-10,61),s.smooth(y,550,748)))
    c=s.scale(c,s.sub(1,s.mul(.35,s.gauss(y,280,150),s.smooth(s.abs(x),342,497))))
    glow=s.mul(s.gauss(x,0,327),s.smooth(y,545,747),s.gauss(z,27,88))
    c=s.addv(c,s.scale((31,41,49),glow))
    c=s.mix(c,(77,93,107),s.mul(.65,s.smooth(y,480,663),s.smooth(z,-24,35),s.smooth(s.abs(x),196,411)))
    layer=s.mul(s.smooth(s.abs(x),213,447),s.smooth(y,174,336),s.smooth(z,45,7))
    c=s.mix(c,(44,54,61),s.mul(layer,.66))
    g=Geo(col,s.finish(c),'远山 • Apsidal towers')
    l=Geo(col,m['lit'],'远景灯阵 • Pale ring of windows')
    for sig in [-1,1]:
        with g.at(scale=(sig,1,1)),l.at(scale=(sig,1,1)):
            g.part(('西' if sig==-1 else '东')+' • 远侧船坞')
            with g.at((283,607,-8.49)):
                for j,(r,w,z) in enumerate([(43,17,-2),(68,6,-1),(91,19,0),(118,17,3),(131,5,4),(154,33,-3)]):
                    g.ring((0,0,z),r,w,12,[(95,64,53),(119,87,74),(98,78,70),(67,72,76),(129,82,64),(59,75,91)][j],80)
                g.cyl((0,0,-4),60,9,(122,96,83),64)
                g.cyl((0,0,-36),155,61,(64,78,89),72)
            for i in range(42):
                a=i*tau/42
                with g.at((283,607,-8.49),a):
                    g.box((114,0,7),(12,2,5),(85,64,58))
                    if i%7==0:
                        g.tapered([(120,0,-9,14,17,1),(124,0,9.82,7,9,1),(121,0,12.,5,5,.5)],(100,62,51))
            # The copper signal complex now stands on its own dais to the north.
            for x0,y0 in [(204,563),(160,523)]:
                colr=(49,68,88) if y0<478 else (66,91,114)
                g.tapered([(x0,y0,-42,51,60,6),(x0-6,y0,7,36,29,6),(x0-8,y0,12,19,24,3),(x0-7,y0,13,8,12,2),(x0-7,y0,15,3,4,1)],colr)
                g.tapered([(x0-18,y0-6,-24,11,29,2),(x0-12,y0-4,11,6,21,1),(x0-10,y0-3,19,4,9,.5)],(36,98,149))
            g.part(('西' if sig<0 else '东')+' • 远港界墙')
            # Raised industrial parapet under the overhanging talons
            g.arc((0,447,0),[(382,-63),(386,-15),(395,2),(401,4),(414,6),(436,8),(452,9),(492,11),(514,-41)],(38,48,59),48,-.149,.38)
            for i in range(20):
                a=-.132+.49*i/19
                with g.at((0,447,0),a):
                    g.box((445,0,7),(68,1.3,4),(39,48,64))
                with l.at((0,447,0),a):
                    if i%3==0:l.box((391,0,5),(4,1,1.2),(97,112,120))
            # Lower the boundary wall beneath the landing of the amber outpost.
            shape=[(458,-45),(411,-7),(426,-2),(429,4),(436,4.1),(443,7),(485,6),(498,-47)]
            rows=[]
            for a in np.linspace(.36,pi/2,90):
                offset=11.74*smooth(.347,.438,a)*smooth(1.025,.827,a)
                rows.append([(r*cos(a),447.+r*sin(a),z-offset) for r,z in shape])
            g.loft(rows,(59,79,91))
            for j in range(7):
                x=408+j*24
                g.tapered([(x,188,-86,48,99,7),(x,181,-32,50,100,7),(x,172,-21,42,72,7)],(28,39,46))
            # high arch at the near edge of the city absorbs the ends of the service alleys
            g.prism([(215,-17),(235,-25),(258,-33),(325,-33),(358,-29),(355,-66),(219,-67)],-1,115,(18,26,33),'Y')
            g.box((285,20,-90),(98,67,177),(20,25,29),5)
            g.prism([(195,-45),(213,-9),(219,-4),(238,-1),(243,-11),(246,-21),(239,-71)],-14,48,(17,22,26),'Y')
            g.loft([[(x,y,z-h) for x,z in [(225,-12),(262,-7),(267,-4),(325,-9),(377,-4),(380,-53),(225,-58)]] for y,h in [(-10.,0.),(15.,.0),(37.,4.2),(67.,12.19),(91.,17.7),(117.,22.)]],(17,23,29))
    g.finish();l.finish()

