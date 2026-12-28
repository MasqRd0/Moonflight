"""The Hall of the Surveyors. Traces of brass, tiered ivory paving and prismatic surveillance."""
from utility import *
from turn import gallery_coords,DS
from vaults import camera_segment
from effects import scanner
from interior import deck_panel
from millwork import obelisk_panel,upper_taper,optical_arm,branch_points,underslung,tower_base
CX,CY=-.266,20.698
H=4.025
EY=20.859
def marble():
    s=Shader('月华 • Stone in reflected light')
    p=s.source('ShaderNodeTexCoord','Object');x,y,z=s.split(p)
    nx,ny,nz=s.split(s.norm())
    eye=s.eye()
    d=s.mul(s.dist(),1/DS)
    dx=s.sub(x,CX);dy=s.sub(y,CY)
    r=s.v('LENGTH',s.xyz(dx,dy,0.))
    n=s.noise(s.mult(p,(1.48,1.154,1.536)),21.374,4,.63,.306)
    l=s.noise(s.mult(p,(1.97,2.218,.698)),3.148,4,.574,.46)
    grain=s.add(.987,s.mul(.223,s.sub(n,.5)),s.mul(.198,s.sub(l,.5)))
    c=s.scale(s.pigment(),grain)
    # Long cast shadows from the central spire and both pairs of jambs
    top=s.abs(nz)
    tunnel=s.smooth(x,-1.047,-3.536)
    nave=s.smooth(y,16.1,18.41)
    side=s.smooth(x,.621,-1.873)
    under=s.smooth(z,H-.17,H+.007)
    ambient=s.add(.184,s.mul(.449,top),s.mul(.129,s.abs(nx)),s.mul(.141,s.abs(ny)))
    q=s.mul(s.gauss(y,20.677,1.162),s.gauss(x,-3.514,1.962))
    ambient=s.add(ambient,s.mul(.323,side),s.mul(.129,q))
    occlusion=s.mul(s.smooth(r,1.627,.527),.387)
    cone=s.mul(s.gauss(s.sub(y,s.mul(dx,.408)),20.618,1.367),s.smooth(x,-.922,.36))
    slots=s.mul(s.smooth(y,19.963,20.367),s.smooth(y,21.332,20.957),s.gauss(x,-5.077,.416))
    cast=s.mul(s.sub(1,occlusion),s.sub(1,s.mul(.322,cone)),s.sub(1,s.mul(.571,slots)))
    foot=s.add(s.mul(s.gauss(x,-3.715,.271),s.gauss(s.abs(s.sub(y,20.877)),.671,.297)),s.mul(s.gauss(y,16.798,.39),s.gauss(s.abs(dx),.992,.388)))
    c=s.scale(c,s.mul(ambient,cast,s.sub(1,s.mul(.671,foot)),s.add(.509,s.mul(.499,under))))
    c=s.mult(c,(.931,.978,1.023))
    # pools of warm light and the pearl edge of the near ramp
    k=s.mul(s.gauss(y,18.617,1.272),s.gauss(x,-.349,.43),s.smooth(top,.512,.93))
    c=s.addv(c,s.scale((56,52,49),s.mul(k,grain)))
    c=s.addv(c,s.scale((13,11,8),s.mul(side,s.smooth(x,-4.8,-4.),nave,top,grain)))
    c=s.addv(c,s.scale((15,16,24),s.mul(under,s.pow(s.inv(s.facing()),2),s.gauss(r,1.47,.71))))
    shadow=s.mul(s.smooth(d,3.664,1.241),s.smooth(x,-.846,.42),nave)
    c=s.scale(c,s.sub(1,s.mul(.103,shadow)))
    far=s.smooth(d,3.103,24.664)
    c=s.mix(c,(146,148,153),s.mul(far,.773))
    c=s.mix(c,(94,95,107),s.mul(.682,s.smooth(y,21.82,23.31),s.smooth(d,2.,4.4)))
    c=s.mix(c,(113,108,115),s.mul(.871,s.smooth(y,21.718,24.05),s.smooth(d,1.553,4.098)))
    c=s.scale(c,s.sub(1,s.mul(.149,q)))
    return s.finish(c)
def obsidian():
    s=Shader('深灰玄石 • Carved sentinels')
    p=s.source('ShaderNodeTexCoord','Object');x,y,z=s.split(p)
    nx,ny,nz=s.split(s.norm())
    dx=s.sub(x,CX);dy=s.sub(y,CY)
    r=s.v('LENGTH',s.xyz(dx,dy,0.))
    dist=s.mul(s.dist(),1/DS)
    n=s.noise(s.mult(p,(1.131,1.461,.672)),65.718,3,.597,.42)
    blotches=s.noise(s.mult(p,(1.531,2.12,.826)),8.136,3,.65,.13)
    grain=s.add(.998,s.mul(.164,s.sub(n,.5)),s.mul(.213,s.sub(blotches,.5)))
    c=s.scale(s.pigment(),grain)
    # Facets separate the cool faces from those exposed to the open vault
    light=s.smooth(x,.321,-1.034)
    inner=s.mul(s.smooth(r,1.557,.794),light,s.smooth(z,6.742,5.713))
    door=s.mul(s.gauss(x,-3.687,.51),s.gauss(y,20.944,.996))
    entry=s.mul(s.gauss(y,16.749,.485),s.gauss(s.abs(dx),1.009,.413))
    lower=s.smooth(z,3.78,5.64)
    direct=s.add(.462,s.mul(.191,s.abs(nx)),s.mul(.137,s.abs(ny)),s.mul(.216,s.abs(nz)),s.mul(.42,inner),s.mul(.252,door))
    c=s.scale(c,s.mul(direct,s.add(.691,s.mul(.302,lower))))
    # silver channel on the southwest panel and on the inner cheeks of the exit
    front=s.mul(s.gauss(dx,-.464,.202),s.gauss(dy,-.499,.272))
    sheen=s.add(s.mul(.906,front),s.mul(.773,door,s.smooth(x,-3.919,-3.634)),s.mul(.421,door,s.gauss(y,EY,.721)))
    c=s.addv(c,s.scale(s.addv((8,7,6),s.scale(c,.379)),s.mul(sheen,grain)))
    c=s.mult(c,(.904,.944,1.044))
    c=s.addv(c,s.scale((11,8,5),s.mul(door,s.smooth(z,2.664,4.66))))
    c=s.addv(c,s.scale((20,14,10),s.mul(entry,s.gauss(z,4.886,.512),s.abs(nx),s.gauss(x,-.196,1.027))))
    edge=s.pow(s.inv(s.facing()),4.)
    c=s.addv(c,s.scale((6,9,14),edge))
    c=s.mix(c,(34,35,45),s.mul(.243,s.smooth(dist,1.41,6.791)))
    c=s.addv(c,s.scale((4,6,8),s.smooth(z,6.634,4.29)))
    # Scattered light is brighter on the left side of the room and as the floor drops away
    mist=s.mul(s.smooth(dist,3.463,17.19),.857)
    # The nave has a pearly lower haze and falls into deep cold shade overhead.
    back=s.mul(s.smooth(y,21.8,23.96),s.smooth(dist,1.832,4.149))
    shade=s.smooth(z,1.251,8.41)
    c=s.mix(c,s.mix((132,128,132),(53,55,63),shade),s.mul(mist,s.sub(1,s.mul(.355,back))))
    c=s.mix(c,s.mix((115,112,120),(39,42,48),s.smooth(z,1.223,7.754)),s.mul(back,.934))
    # Gold falloff at the near cheek of the western pylon.
    cheek=s.mul(s.gauss(x,-3.682,.275),s.gauss(y,20.298,.284),s.smooth(x,-3.826,-3.657))
    c=s.addv(c,s.scale((17,9,4),s.mul(cheek,s.gauss(z,5.187,.501))))
    shine=s.mul(s.smooth(x,-4.136,-4.941),s.gauss(s.abs(s.sub(y,EY)),.509,.132))
    c=s.addv(c,s.scale(s.addv((9,11,12),s.scale(c,.67)),s.mul(shine,s.smooth(z,4.398,5.771),s.add(.478,s.mul(1.242,blotches)))))
    c=s.addv(c,s.scale((4,7,6),s.mul(s.gauss(x,-5.914,.569),s.smooth(y,20.734,21.59),grain)))
    low=s.mul(s.smooth(z,1.432,-6.371),s.smooth(dist,1.141,8.8))
    c=s.mix(c,(148,145,153),low)
    night=s.mul(s.smooth(r,1.213,.787),s.smooth(z,H+.166,H+.388),s.smooth(z,H+2.398,H+1.846),s.smooth(dx,-.416,-.226))
    c=s.mix(c,(26,32,39),s.mul(.491,night))
    return s.finish(c)
def skyhall():
    s=Shader('穹灯 • Veiled daylight')
    p=s.source('ShaderNodeTexCoord','Object');x,y,z=s.split(p)
    nx,ny,nz=s.split(s.eye())
    d=s.mul(s.dist(),1/DS)
    v=s.gauss(z,4.409,6.091)
    lower=s.smooth(z,1.005,-7.921)
    a=s.mul(s.gauss(x,-6.4,7.721),s.gauss(z,3.21,6.23))
    b=s.mul(s.gauss(y,20.146,6.993),s.gauss(z,4.331,6.912))
    warm=s.mul(s.smooth(x,1.712,-4.353),s.gauss(z,4.963,10.4))
    t=s.anim('Exit',[(2,0),(151.5,0.),(152.3,.146),(153,.961),(153.7,1.),(154.87,1.)])
    high=s.smooth(nz,.33,-.319)
    c=s.mix((122,121,127),(32,34,39),high)
    c=s.addv(c,s.scale((122,117,113),s.mul(a,v)),s.scale((88,87,85),s.mul(b,warm)))
    c=s.addv(c,s.scale((27,24,23),lower))
    # Porte-cochère against the white horizon
    out=s.mix((70,72,77),(203,198,203),s.smooth(nz,-.247,.61))
    exit_early=s.anim('Luminance adaptation',[(145,1.),(152.22,1.39),(153.527,1.07),(153.98,.926),(154.24,.661),(154.666,.217),(154.87,.021)])
    out=s.mix(s.mix((102,104,111),(207,198,199),s.smooth(nz,-.244,.706)),out,s.sat(exit_early))
    out=s.addv(out,s.scale((111,110,112),s.mul(s.gauss(nz,.498,.281),s.smooth(ny,.064,-.066),exit_early)))
    out=s.addv(out,s.scale((68,68,73),s.mul(s.gauss(nz,.411,.237),s.smooth(ny,.347,-.178),exit_early)))
    c=s.mix(c,out,t)
    tex=s.noise(s.mult(p,(.557,.662,4.47)),.231,4,.58,.436)
    c=s.scale(c,s.add(.974,s.mul(.071,tex)))
    return s.finish(c)
def beam_material():
    s=Shader('探照 • Blue sweep and alert')
    u,v,w=s.split(s.source('ShaderNodeTexCoord','Object'))
    f=s.facing()
    theta=s.m('ARCTAN2',v,u)
    stripes=s.pow(s.fac(s.m('COSINE',s.add(s.mul(theta,15),s.mul(w,.27))),.5,1.),27)
    thread=s.pow(s.fac(s.m('COSINE',s.mul(theta,35)),.5,1.),75)
    fringe=s.pow(s.inv(f),3.811)
    lamp=s.mul(s.inv(s.source('ShaderNodeNewGeometry','Backfacing')),s.pow(s.sat(s.inv(w)),1.847))
    # The camera crosses into one of the beams. Its back surface is a much softer volume.
    tail=s.pow(s.sat(s.inv(w)),1.271)
    alarm=s.anim('警戒 • Crossing',[(2,0),(152.033,0),(152.133,.092),(152.21,.628),(152.289,1.),(153.881,1),(154.04,0)])
    c=s.mix((152,222,261),(283,74,44),alarm)
    weight=s.add(.134,s.mul(.216,stripes),s.mul(.023,thread),s.mul(.198,fringe),s.mul(.357,s.pow(s.smooth(w,.466,.003),2.812)))
    weight=s.mul(weight,s.anim("Sweeping",[(2,.0),(144,1.12),(149.4,1.023),(150.411,.887),(151.23,.687),(152.,.769),(152.36,.379),(152.74,.114),(153.19,.126),(153.63,.081),(153.86,0.)]))
    return s.finish(c,s.mul(lamp,weight),True)
def quay_poles(g,h,w=.432,c=(22,26,33),core=False,bright=False):
    # Halfway separator is a fine copper buckle, repeated on all sides
    def piece(z0,z1,side,width):
        center=(z0+z1)*.5
        g.tapered([(0,0,z0,width*.914,width*.914,.036),(0,0,z0+.074,width,width,.024),(0,0,z1-.114,width,width,.018),(0,0,z1,width*.944,width*.944,.036)],c)
        for j in range(4):
            with g.at(a=pi*.5*j):
                for k in [-1,1]:
                    g.box((k*width*.418,-width*.494,center),(.021,.043,z1-z0-.119),tint(c,1.316),.005)
                    g.box((k*width*.403,-width*.503,center),(.007,.032,z1-z0-.171),tint(c,.731))
                g.box((0,-width*.489,center),(.335*width,.022,z1-z0-.496),tint(c,.931),.007)
    piece(-9.382,h-.027,-1,w);piece(h+.026,17.44,1,w)
    accent=(103,58,32) if bright else (78,53,41)
    g.box((0,0,h),(w*.94,w*.951,.157),accent,.013,tint(accent,1.092))
    g.box((0,0,h),(.974*w,.974*w,.019),(24,19,21),.004)
    if core:return
    for j in range(4):
        with g.at((0,-.0,h),j*pi*.5):
            white=bright and j in [1,3]
            if not bright and j in [0,2]:white=False
            if bright and j not in ([2,1] if bright==2 else [1]):continue
            if bright==2:white=j==2
            with g.at((0,-.502*w,0),scale=(w/.43,1.,1.)):
                for k in [1,-1]:
                    with g.at(scale=(1.,1.,k)):
                        tablet(g,k==1,white,(23,27,35) if bright==2 and j==1 else None)
def tablet(g,dark=False,white=False,c=None):
    if c is None:c=((132,132,132) if dark else (139,136,137)) if white else ((41,45,55) if dark else (39,44,51))
    g.box((0,-.007,-1.288),(.267,.012,2.49),tint(c,.538),.004)
    g.box((0,-.013,-1.258),(.221,.022,2.247),tint(c,.833),.007)
    g.box((0,-.028,-1.341),(.249,.034,1.758),tint(c,.782),.01)
    # The epitaph is recessed between two inverted crescents.
    with g.at((0,-.013,-.102),pi*.5,axis='X'):
        g.cyl((0,0,.014),.054,.033,tint(c,.942),24)
        g.ring((0,0,.034),.058,.005,.003,tint(c,.552),24)
    for k in [-1,1]:
        with g.at(scale=(k,1,1)):
            g.box((.134,-.031,-1.63),(.014,.037,2.511),tint(c,1.177),.003)
            g.box((.121,-.038,-1.139),(.013,.041,1.727),tint(c,.562),.003)
            g.box((.108,-.043,-1.163),(.011,.023,1.658),tint(c,1.096),.002)
            outline=[(.001,-.257),(.016,-.281),(.039,-.302),(.073,-.339),(.102,-.399),(.102,-.46),(.088,-.391),(.067,-.358),(.043,-.337),(.027,-.301),(.0,-.285)]
            g.prism(outline,-.036,-.062,tint(c,.36),'Y')
            g.prism([(.017,-.212),(.028,-.168),(.066,-.14),(.098,-.109),(.118,-.076),(.123,-.052),(.147,-.052),(.136,-.111),(.115,-.177),(.111,-.312),(.091,-.275),(.065,-.25),(.038,-.238),(.017,-.23)],-.007,-.061,c,'Y')
            g.prism([(.035,-.225),(.037,-.17),(.086,-.126),(.135,-.063),(.152,-.061),(.093,-.139),(.047,-.179),(.046,-.237)],-.061,-.067,tint(c,1.211),'Y')
            g.prism([(.002,-.266),(.028,-.269),(.068,-.283),(.091,-.302),(.116,-.346),(.132,-.401),(.141,-.469),(.115,-.45),(.1,-.383),(.078,-.322),(.052,-.297),(.0,-.277)],-.035,-.066,tint(c,1.21),'Y')
            g.prism([(.008,-.274),(.037,-.308),(.073,-.339),(.092,-.426),(.069,-.396),(.037,-.355),(.008,-.36)],-.051,-.055,tint(c,.711),'Y')
            g.prism([(.14,-.34),(.129,-.384),(.129,-2.636),(.157,-2.446),(.151,-.781),(.161,-.459)],-.031,-.067,tint(c,1.146),'Y')
    path=[(.1*cos(k*pi/20),-.469+.114*sin(k*pi/20)) for k in range(21)]+[(-.1,-2.494),(-.051,-2.57),(.047,-2.57),(.1,-2.45)]
    g.prism(path,-.048,-.064,c,'Y')
    with g.at((-.026,-.066,-.884),pi/2,axis='X',scale=(.413,1.,.591)):
        for j in range(4):g.ring((-.13,-.147,.005*j),.313+j*.043,.007,.004,tint(c,.912),22,-1.714,1.83)

def hall(col,m):
    g=Geo(col,m['obelisk'],'暗厅 • Hall of pillars')
    for sd in [-1,1]:
        g.part('中枢 • 前殿立柱 '+('东' if sd>0 else '西'))
        with g.at((CX+sd*1.013,16.833,0)):
            quay_poles(g,4.954,.419,(27,33,41))
        g.part('中枢 • 出口立柱 '+('北' if sd>0 else '南'))
        with g.at((-3.78,20.954+sd*.721,0),0):
            quay_poles(g,5.512,.355,(14,21,27),bright=2 if sd<0 else 1)
    for ix,x in enumerate([-8.65,-5.68,-2.882,.684,3.937,7.563]):
        for iy,y in enumerate([14.126,17.603,23.269,26.931,31.38]):
            if x==-2.882 and iy in (1,2):continue
            if x<-4 and iy==2:continue
            if y==14.126 and ix==3:continue
            if x==.684 and iy==1:continue
            g.part('中枢 • 廊柱 %s%d'%(chr(65+ix),iy+1))
            with g.at((x,y,0)):
                quay_poles(g,5.217+.371*(iy%2),.479 if ix%2 else .648,(43,44,51) if x<-2 else (24,29,36),core=ix%3==0 or iy%2)
    for sd in [-1,1]:
        g.part('中枢 • '+('东' if sd>0 else '西')+'侧廊')
        with g.at((CX,CY,0),scale=(sd,1,1)):
            if sd>0:g.box((7.317,1.171,1.078),(1.257,11.144,19.06),(44,45,53),.137)
            else:
                for v in [-1,1]:g.box((7.317,4.456*v,1.078),(1.257,4.691,19.06),(44,45,53),.137)
            for i in range(5):
                y=-4.978+i*2.671
                if sd<0 and i==2:continue
                g.box((6.234,y,1.353),(.815,.843,20.437),(31,34,41),.069)
                g.box((6.181,y,1.756),(.938,.618,19.693),(42,49,56),.09)
                g.box((6.01,y,2.026),(.892,.371,21.253),(32,37,43),.037)
                g.box((5.78,y,1.847),(.883,.322,20.78),(27,31,39),.041)
    g.part('中枢 • 地基与围护墙')
    g.box((0,30.896,3.195),(18.13,1.121,24.326),(29,31,35))
    for j in range(9):
        x=-8.482+j*2.105
        g.box((x,29.871,3.91),(.551,.661,24.447),(36,38,46),.113)
    g.box((0,19.719,-9.147),(22.756,12.018,1.015),(86,82,91))
    g.box((0,20.191,16.164),(27.92,22.151,1.111),(36,39,48))
    g.finish()
    # deep gallery and spacers below the flight level
    h=Geo(col,m['porcelain'],'深处 • Lower circulation')
    for k in range(3):
        h.part('中枢 • 低层连桥 %02d'%(k+1))
        z=H-.331-k*4.326
        for x,y,w in [(3.54,CY,7.486),(-1.733,23.283,12.301)]:
            with h.at((x-.5*w,y,z),-pi/2,scale=(.88,1.,1.)):underslung(h,w,k)
            h.box((x,y,z),(w,.801,.126),(79,83,96),.017)
            for j in [-1,1]:
                h.box((x,y+j*.394,z+.04),(w,.026,.065),(132,99,72),.005)
        for x in (-4.549,3.734):
            with h.at((x,20.577-5.78,z)):underslung(h,11.56,k)
            h.box((x,20.577,z),(.891,11.56,.135),(96,98,107),.023)
            for j in [-1,1]:h.box((x+j*.431,20.815,z+.049),(.044,10.251,.061),(138,101,78),.008)
    h.finish()
    a=Geo(col,m['veils'],'虚空 • Daylight through the colonnade')
    # The pale background remains behind the exterior blockwork and posts.
    a.box((0.,33.311,3.091),(40.,.045,42.),(103,107,116))
    a.box((-16.571,17.482,3.021),(.037,39.995,42.),(113,112,116))
    a.box((15.31,20.414,4.274),(.055,38.731,42.),(108,108,119))
    a.finish()
    set_env(col,m['glow'],'西隅 • Luminous mist',[
        ((-4.216,23.237,4.917),3.58,(258,247,237),(.87,.771,1.72)),
        ((-2.449,22.081,4.291),2.3,(142,133,121),(.982,.654,1.664)),
        ((-1.079,24.002,5.474),3.1,(177,173,157),(1.031,.781,1.81)),
        ((-.818,22.669,3.627),1.876,(153,137,114),(1.104,.616,1.301)),
        ((-1.108,21.289,5.393),1.227,(71,71,67),(.81,.661,2.711)),
        ((-1.018,23.096,3.478),2.674,(87,91,97),(2.403,.673,.954)),
        ((3.394,24.116,4.161),4.412,(69,70,73),(1.014,.753,1.221))],[(2,0),(138,1.083),(142,1.141),(145.83,1.254),(146.64,1.091),(148.5,.34),(149.1,.104),(149.5,.039),(150,.056),(151,.042),(152,.036),(152.98,.027),(153.61,0.)],35,18)
    set_env(col,m['glow'],'西风 • Light on the entrance',[
        ((-.461,14.758,4.75),.848,(101,86,77),(.748,1.151,1.994)),
        ((-.18,16.976,4.624),1.27,(102,99,94),(.911,.89,2.181)),
        ((.096,14.989,5.06),1.613,(51,50,43),(.827,.977,1.381)),
        ((-.928,15.28,5.378),.861,(68,68,77),(.478,1.412,2.76))],[(2,0),(139,.672),(142.6,1.08),(145,.946),(146.333,.49),(147.3,.0),(147.918,0.)],29,17)
def roundabout(col,m):
    o=Geo(col,m['obelisk'],'主台 • Corbelled foundation')
    g=Geo(col,m['porcelain'],'白瓷与铜 • Circular landing')
    with g.at((CX,CY,H)),o.at((CX,CY,H)):
        o.arc((0,0,0),[(2.175,-.024),(2.163,-.16),(2.137,-.237),(2.06,-.282),(2.038,-.536),(1.965,-.764),(1.819,-.835),(1.781,-1.314),(1.426,-1.814),(1.297,-2.058),(1.172,-2.291),(1.103,-3.044),(.717,-3.198),(.61,-3.673),(.782,-3.774),(.765,-5.951),(.18,-7.112),(.0,-6.888),(.0,-.025)],(28,33,41),128)
        for i in range(16):
            with o.at(a=tau*i/16):
                o.tapered([(1.367,0,-2.117,.304,.143,.013),(1.733,0,-1.571,.216,.247,.014),(1.784,0,-.845,.29,.266,.024),(1.987,0,-.377,.307,.342,.027),(1.941,0,-.134,.371,.386,.029)],(34,42,56))
                o.box((1.934,.0,-.602),(.174,.223,.278),(21,27,38),.027)
        g.cyl((0,0,-.063),2.17,.102,(92,91,98),156)
        g.cyl((0,0,-.003),2.133,.029,(137,139,145),156)
        # Inlaid radial floor plates with recessed lines, gilt edges and worn terrazzo.
        for j in range(12):
            a=j*pi/6
            with g.at(a=a):
                c=tint((134,134,139),1-.03*(j%3))
                g.ring((0,0,.014),1.591,1.011,.012,c,12,-.258,.259)
                g.ring((0,0,.021),1.867,.461,.011,tint(c,1.079),11,-.256,.253)
                g.ring((0,0,.025),1.166,.268,.019,tint(c,.963),13,-.26,.26)
                g.ring((0,0,.021),1.457,.268,.011,tint(c,.881),12,-.255,.258)
                for sd in [-1,1]:
                    with g.at(scale=(1,sd,1)):
                        g.prism([(1.328,.034),(1.368,.243),(1.472,.348),(1.618,.324),(1.627,.029),(1.546,.172),(1.461,.164)],.022,.029,tint(c,.824))
                        g.prism([(1.672,.023),(1.813,.047),(1.947,.169),(2.041,.287),(2.026,.319),(1.793,.106)],.024,.03,tint(c,.931))
                        g.ring((1.283,.065,.031),.316,.007,.003,tint(c,.707),16,.023,1.372)
                g.ring((1.87,0,.032),.122,.003,.002,tint(c,.852),31)
                g.prism([(1.723,.008),(1.861,-.021),(1.924,.0),(1.814,.019)],.031,.037,tint(c,.827))
        for r,w,z,c in [(.659,.167,.068,(91,74,62)),(.7,.076,.081,(148,88,57)),(.778,.101,.072,(88,81,78)),(.846,.048,.061,(142,147,154)),(.904,.057,.049,(105,107,111)),(.932,.024,.051,(150,155,163)),(.952,.006,.048,(78,79,82)),(1.036,.122,.041,(161,162,167)),(1.112,.009,.039,(115,116,118)),(1.127,.007,.046,(123,121,132)),(1.276,.012,.045,(93,92,96)),(1.296,.005,.04,(62,63,70)),(1.312,.008,.04,(92,94,104)),(1.631,.007,.038,(103,111,121)),(1.654,.006,.036,(66,64,62)),(1.671,.016,.041,(116,118,124)),(2.053,.019,.041,(81,81,86)),(2.078,.005,.043,(127,123,127)),(2.122,.042,.021,(106,99,98)),(2.169,.057,.012,(145,93,66)),(2.174,.034,.021,(179,125,91)),(2.157,.015,.021,(95,65,57))]:
            g.ring((0,0,z-.009),r,w,.021,c,159)
        o.ring((0,0,-.119),2.182,.045,.046,(52,44,46),145)
        o.ring((0,0,-.249),2.112,.043,.027,(37,44,52),135)
        o.ring((0,0,-.562),2.012,.051,.036,(55,64,71),125)
        tower_base(o)
    o.finish();g.finish()
def lantern(col,m):
    g=Geo(col,m['obelisk'],'黑曜 • Axial tower')
    with g.at((CX,CY,H)):
        g.cyl((0,0,.995),.644,1.939,(18,23,29),8,phase=pi/8)
        # Narrow upper shaft, faceted shoulder and copper heel
        g.arc((0,0,0),[(.566,.0),(.683,.0),(.688,.043),(.646,.085),(.636,.212),(.636,1.733),(.651,1.838),(.632,1.899),(.527,1.943),(.476,2.048),(.407,2.129),(.381,2.228),(.352,2.45),(.339,4.61),(.411,4.65),(.446,14.744),(.288,14.689),(.287,.17)],(31,36,49),8,pi/8,2*pi+pi/8,caps=False)
        g.ring((0,0,.058),.672,.067,.065,(65,48,37),64)
        g.ring((0,0,.139),.619,.023,.017,(29,39,44),48)
        for j in range(8):
            with g.at(a=j*pi*.25):
                g.part('中枢黑曜塔 • 立面 %02d'%(j+1))
                color=[(26,32,41),(23,29,36),(28,32,41),(27,31,40),(33,37,41),(31,38,45),(36,43,51),(47,52,63)][j]
                g.box((0,-.567,.951),(.484,.11,1.716),color,.021)
                g.box((0,-.618,.969),(.447,.037,1.711),tint(color,.946),.011)
                g.tapered([(0,-.563,1.75,.507,.146,.017),(0,-.545,1.926,.493,.163,.017),(0,-.418,2.054,.403,.157,.014),(0,-.323,2.171,.316,.144,.017),(0,-.282,2.391,.243,.114,.011),(0,-.271,3.766,.231,.103,.017)],tint(color,1.084))
                for sd in (-1,1):
                    g.box((.212*sd,-.627,.936),(.023,.037,1.755),tint(color,1.184),.006)
                    g.box((.214*sd,-.628,.933),(.012,.042,1.754),tint(color,.829),.004)
                    g.beam((.206*sd,-.619,1.876),(.143*sd,-.338,2.237),.026,.041,tint(color,1.36),.005)
                    g.box((.104*sd,-.344,3.064),(.018,.076,1.584),tint(color,1.053),.005)
                obelisk_panel(g,color,2 if j==7 else 1 if j==6 else 0)
                upper_taper(g,color,j)
        for sd in [-1,1]:
            g.part('中枢黑曜塔 • 探照灯摇臂 '+('东' if sd>0 else '西'))
            with g.at(scale=(sd,1,1)):
                optical_arm(g)
                g.box((.267,-.228,3.062),(.189,.23,.187),(28,35,43),.039)
                g.rod((.246,-.203,3.111),(.327,-.256,3.068),.083,(29,35,48),.079,18)
    g.finish()
    for sd in [-1,1]:
        x=CX+sd*.311
        g=Geo(col,m['lit'],'镜片 • Prism')
        lens=(x,20.451,7.104)
        g.orb(lens,.023,(164,228,263),14,10)
        g.finish()
        p=Vector(lens)
        a=[(139,(sd*.554,-.222,-1),1.),(144.66,(sd*.591,-.237,-1),1.),(146.85,(sd*.573,-.229,-1),1.),(149.1,(sd*.554,-.237,-1),1.),(150.34,(sd*.522,-.271,-1),1.),(151.446,(sd*.477,-.35,-1),1.),(152.067,(sd*.733,-.342,-1),1.),(152.42,(sd*.992,-.386,-1),1.03),(152.839,(sd*1.373,-.101,-1),1.05),(153.67,(sd*1.763,-.024,-1.),1.12),(154.27,(sd*1.776,.147,-1),.71)]
        scan=scanner(col,m,m['rayH'],'巡行 %d'%sd,p,(sd*.72,-.326,-1),1.356,6.321,a,False)
        set_env(col,m['glow'],'棱光 • Searchlight aureole',[(p,.094,(76,141,154),(1.1,1.026,1.09)),(p+Vector((sd*.092,-.061,-.176)),.381,(25,42,57),(1.,.83,1.163))])

def paths(col,m):
    g=Geo(col,m['porcelain'],'光路 • Cold-silver bridges')
    # Ascending tongue that emerges between the first pair of pillars
    angle=atan2(H-3.495,1.141)
    length=hypot(H-3.495,1.141)
    with g.at((CX,17.484,3.495),angle,axis='X'):
        g.box((0,length*.5,-.146),(.824,length+.127,.257),(48,55,65),.024)
        deck_panel(g,-.301,.301,-.083,length+.017,.013,(139,144,157),17,0)
        for sd in [-1,1]:
            with g.at(scale=(sd,1,1)):
                g.box((.339,.622,-.016),(.116,length+.123,.127),(97,98,107),.021)
                g.box((.303,.637,.033),(.022,length+.166,.053),(58,61,66),.007)
                g.box((.365,.625,.067),(.067,length+.081,.141),(123,129,139),.013)
                g.box((.368,.629,.125),(.059,length+.082,.038),(157,158,163),.009)
                g.box((.365,.628,.15),(.021,length+.014,.011),(114,117,121),.003)
                for t in [.101,length-.123]:
                    g.tapered([(.362,t,.093,.138,.21,.032),(.363,t,.162,.112,.152,.022),(.364,t,.198,.065,.072,.011)],(139,141,143))
                    g.prism([(.31,t-.06),(.328,t+.018),(.359,t+.087),(.421,t-.031),(.363,t-.056)],.155,.178,(117,118,126))
        for j in range(5):
            t=.116+j*.221
            g.prism([(-.261,t),(-.017,t+.072),(.257,t+.022),(.251,t+.029),(-.041,t+.085)],.024,.028,(81,87,91))
    g.part('中枢 • 出口细铜桥')
    with g.at((-1.864,EY,H),pi*.5,scale=(1,1,1)):
        for i in range(3):
            lo=i*1.084
            deck_panel(g,-.419,.419,lo,lo+1.084,.0,(177,175,174),i+11,i%2)
            g.box((0,lo+.538,-.183),(.988,1.089,.23),(57,66,78),.019)
            for k in [-1,1]:
                with g.at(scale=(k,1,1)):
                    g.box((.446,lo+.539,-.054),(.058,1.079,.127),(164,124,88),.004)
                    g.box((.461,lo+.54,.013),(.012,1.076,.009),(192,155,116))
                    g.box((.381,lo+.537,.009),(.036,1.079,.018),(147,148,152),.004)
                    g.box((.398,lo+.539,.014),(.005,1.071,.011),(91,91,94))
                    for j in range(17):
                        t=lo+.026+j*.062
                        g.beam((.331,t,.01),(.372,t+.036,.012),.004,.006,(139,140,144))
        g.box((0.,3.237,-.027),(1.195,.051,.086),(86,89,96),.006)
    g.part('中枢 • 廊桥')
    # horizontal dark branch and the shadow of the cross bridge below
    g.box((-4.688,20.678,3.891),(.97,5.71,.217),(92,91,101),.016)
    for k in [-1,1]:
        g.box((-4.688+k*.538,20.648,3.965),(.047,5.713,.041),(154,125,98),.005)
        g.box((-4.688+k*.387,20.626,3.997),(.018,5.74,.023),(55,61,66),.003)
        g.box((CX+1.788*k,21.178,H-.05),(1.142,.996,.104),(69,76,82),.017)
    with g.at((-4.688,17.823,3.891)):underslung(g,5.71,1)
    branch_points(g,H,CX,CY)
    g.finish()

def outbound(col,m):
    g=Geo(col,m['obelisk'],'临界 • Final portal')
    for sd in [-1,1]:
        g.part('极光门 • '+('北' if sd>0 else '南')+'柱')
        with g.at((-5.159,EY,0),pi*.5,scale=(sd,1,1)):
            g.box((1.91,.601,4.136),(2.864+(sd*.013),1.152,17.426),(29,30,39),.019)
            g.box((1.122,.416,4.),(1.08,1.32,14.244),(27,30,37),.121)
            g.box((.642,.021,4.738),(.259,.444,13.611),(31,36,42),.022)
            g.box((.583,-.167,6.059),(.096,.132,10.866),(37,41,47),.013)
            g.box((.684,-.253,5.479),(.062,.139,11.846),(51,54,61),.014)
            g.box((.796,-.227,5.214),(.143,.161,9.461),(32,31,42),.018)
            g.box((.513,.118,5.698),(.039,.44,12.078),(39,45,51),.007)
            g.box((.731,-.061,4.106),(.331,.795,.66),(23,29,35),.044)
            g.box((.526,-.087,4.143),(.149,.247,.46),(46,52,57),.014)
            g.box((.467,-.18,4.131),(.077,.251,.362),(32,37,48),.018)
            g.box((.597,-.183,4.022),(.199,.334,.138),(24,28,33),.022)
            g.box((.471,-.136,4.328),(.115,.203,.054),(34,38,47),.009)
            g.box((.668,-.275,3.971),(.399,.288,.124),(34,41,57),.021)
    g.part('极光门 • 门槛')
    g.box((-5.393,EY,2.249),(.529,2.327,3.166),(21,29,38),.024)
    g.box((-5.317,EY,3.979),(.373,.979,.109),(117,123,129),.023)
    g.box((-5.447,EY,4.027),(.044,.961,.029),(85,83,87),.008)
    g.finish()
    # Rectangular blocks march away into the overexposed fog outside the opening
    g=Geo(col,m['cliff'],'断层 • Vanishing silhouettes')
    for j,(x,y,z,w,d) in enumerate([(-7.181,20.893,3.336,1.276,1.147),(-8.559,20.868,3.136,1.279,.93),(-10.721,20.828,2.949,2.686,1.209),(-13.96,19.216,2.473,2.828,4.686)]):
        g.box((x,y,z-4.04),(w,d,8.013),(61,60,66),.017)
        g.box((x,y,z-.137),(w*1.047,d*.849,.26),(67,69,75),.014)
        g.box((x,y,z-.384),(w*1.072,d*1.137,.152),(66,63,68),.012)
        for k in [-1,1]:
            g.box((x,y+k*d*.469,z-.007),(w*.912,.073,.123),(66,63,68),.019)
            g.box((x+w*.241,y+k*d*.558,z-1.44),(w*.439,.127,2.286),(53,61,71),.044)
            g.box((x+w*.313,y+k*(d*.471+.154),z-3.971),(w*.186,.471,6.077),(47,55,62),.045)
            g.box((x+w*.194,y+k*d*.463,z-.141),(w*.348,.103,.2),(46,52,57),.033)
    g.box((-8.635,18.986,-.359),(3.24,2.617,6.489),(67,69,73),.057)
    g.box((-9.435,19.553,.744),(3.144,1.779,4.256),(57,63,69),.017)
    g.finish()
def cliff_shader():
    s=Shader('云中石 • Silhouettes')
    p=s.source('ShaderNodeTexCoord','Object');x,y,z=s.split(p)
    d=s.mul(s.dist(),1/DS)
    nx,ny,nz=s.split(s.norm())
    occl=s.smooth(z,3.653,4.188)
    c=s.mult(s.pigment(),(.991,.995,1.032))
    c=s.scale(c,s.add(.721,s.mul(.241,s.abs(nz)),s.mul(.162,s.abs(nx))))
    fog=s.add(.088,s.mul(.791,s.smooth(d,1.74,8.913)),s.mul(.127,occl))
    c=s.mix(c,(147,145,149),s.add(fog,s.mul(.069,s.smooth(y,20.96,19.561))))
    c=s.addv(c,s.scale((72,72,73),s.mul(s.gauss(z,3.302,1.287),s.smooth(y,20.56,21.068),s.smooth(d,3.691,9.063),s.anim('Luminance',[(152.1,.178),(153.192,.314),(153.754,.34),(154.3,.115),(154.88,.032)]))))
    return s.finish(c)
def glow_wall(col,m):
    o=set_env(col,m['glow'],'云隙 • Rim glow',[
        ((-6.774,21.307,4.094),2.143,(221,216,213),(.217,.797,.881)),
        ((-6.945,20.916,4.67),1.638,(122,118,121),(.288,1.161,.713)),
        ((-6.773,21.361,4.417),1.014,(155,146,133),(.373,.838,.893)),
        ((-6.789,20.537,4.251),1.684,(128,122,126),(.238,.897,.917))],[(139,0),(151.33,.031),(152.01,.125),(152.54,.678),(153.287,.146),(153.74,.061),(154.39,.003),(154.87,.0)],35,18)
def veil_shader():
    s=Shader('扫描 • Transmitted light')
    p=s.source('ShaderNodeTexCoord','Object')
    x,y,z=s.split(p)
    t=s.anim('Ray deflection',[(151.2,-1.96),(151.66,-1.51),(152.,-.92),(152.27,-.467),(152.47,-.131),(152.84,.89),(153.5,1.761)])
    v=s.add(s.mul(y,.386),s.mul(x,-.666),t)
    stripes=s.add(s.mul(.152,s.gauss(v,-.648,.018)),s.mul(.132,s.gauss(v,-.414,.014)),s.mul(.111,s.gauss(v,-.032,.014)),s.mul(.17,s.gauss(v,.291,.019)),s.mul(.218,s.gauss(v,.751,.014)),s.mul(.104,s.gauss(v,.952,.033)))
    blue=s.mix((92,168,207),(63,133,166),s.smooth(y,.7,-.21))
    red=s.mix((134,53,48),(84,31,32),s.smooth(y,.5,-.241))
    t=s.anim('Alert',[(151.2,0),(152.09,0),(152.238,.766),(152.32,1.),(154,1)])
    c=s.mix(blue,red,t)
    r=s.v('LENGTH',s.xyz(x,y,0.))
    a=s.source('ShaderNodeObjectInfo','Alpha')
    k=s.mul(s.add(.264,s.mul(.218,y),s.mul(.079,x)),a)
    c=s.addv(c,s.scale((151,113,87),stripes))
    return s.finish(c,s.mul(k,s.add(.531,s.mul(stripes,2.23))),True,alpha=s.mul(.176,a))
def alarm(col,m,path):
    # An animated beam curtain when the flight intersects the search volume
    g=Geo(col,m['veil'],'穿光 • In-beam diffusion')
    g.box((0,0,0),(2.76,1.73,.003),(116,162,226))
    ob=g.finish();ob.rotation_mode='QUATERNION'
    for t,pow in [(151.21,0),(151.39,.053),(151.75,.211),(151.99,.502),(152.11,.44),(152.213,.526),(152.34,.48),(152.5,.379),(152.661,.264),(152.99,.169),(153.277,.122),(153.52,.076),(153.782,0)]:
        cen,q,f=pose_at(path,t)
        key(ob,'location',t,cen+q@Vector((0,0,-.587)));key(ob,'rotation_quaternion',t,q)
        key(ob,'scale',t,(.63,)*3);key(ob,'color',t,(1.,1.,1.,pow))
    show_for(ob,151.21,153.782)
    # Hot alarm lines traverse both sides of the exit. Attach the accents to the jambs.
    g=Geo(col,m['fire'],'迹线 • Sweep on the posts')
    h=Geo(col,m['glow'],'迹线 • Halo')
    for i,(p,q) in enumerate([((-3.628,20.172,4.336),(-3.638,20.21,4.373)),((-3.638,20.21,4.373),(-3.642,20.32,4.737)),((-3.62,20.329,4.097),(-3.644,20.263,4.306)),((-3.652,20.26,4.302),(-3.751,20.356,4.511)),((-3.756,20.354,4.509),(-3.965,20.382,4.912))]):
        g.rod(p,q,.00163,(257,104,98),.00135,8)
        delta=Vector(q)-Vector(p)
        with h.at((Vector(p)+Vector(q))*.5,mat=delta.to_track_quat('Z','Y').to_matrix()):
            h.orb((0,0,0),.026,(123,36,26),16,8,(1,1,delta.length*21))
    for ob in [g.finish(),h.finish(True)]:
        for t,pow,dz in [(152.513,0,-.371),(152.76,.29,-.226),(153.243,.75,.025),(153.49,1,.251),(153.671,1.14,.515),(153.799,0,.631)]:
            key(ob,'location',t,(.151,-.035,dz+.578));key(ob,'color',t,(1,1,1,pow))
        show_for(ob,152.51,153.8)
def build_hall(parent,m,cam):
    _,B=gallery_coords()
    path=clip_path(['path_h.csv'])
    camera_segment(cam,path[1:],B,DS,180)
    root=field_root(parent,'中心 • 大厅坐标系',B,180,DS)
    m.update(obelisk=obsidian(),porcelain=marble(),rayH=beam_material(),veils=skyhall(),cliff=cliff_shader(),veil=veil_shader())
    hall(coll('10.1  灰殿 • Hypostyle',parent),m)
    roundabout(coll('10.2  核心 • Rotunda',parent),m)
    lantern(coll('10.3  天灯 • The watch',parent),m)
    paths(coll('10.4  渡桥 • Reliefs',parent),m)
    exit=coll('10.5  背光 • Final portal',parent)
    outbound(exit,m)
    glow_wall(exit,m)
    fx=coll('10.6  逸光 • Passing sparks',parent)
    alarm(fx,m,path)
    long_dust(fx,m,'尘光',[
        ((.146,18.811,5.118),(.951,5.844,1.127),.477,111,.047),
        ((-1.662,19.152,5.363),(1.766,2.671,.335),.49,68,.046),
        ((-3.741,20.79,4.764),(-3.581,.21,-1.135),.47,76,.033)],43)
    streaks(fx,m,path,[(149.619,1413,245,1468,277,1.266,2.163,.083,(104,221,246)),(150.949,610,128,547,18,1.23,1.719,.097,(78,156,186)),(152.089,670,341,773,315,1.257,2.338,.068,(139,199,218)),(153.577,241,524,318,479,1.231,1.965,.065,(231,187,94)),(154.332,752,401,676,491,1.263,2.867,.137,(115,162,194))])
    adopt(parent,root);visible_group(parent,140.,154.8833333)

