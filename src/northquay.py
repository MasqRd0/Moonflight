"""Outer processional gallery, high fluted signal towers and return steps at the north quay."""
from core import *
from atmosphere import glow_geo
C=(0,447,0)
def patina():
    s=Shader('星港下层 • Rose galleries')
    pos=s.pos();x,y,z=s.split(pos);nx,ny,nz=s.split(s.norm());u=s.abs(x)
    n=s.noise(s.mult(pos,(.431,.36,.942)),.151,3,.67,.451)
    a=s.add(.72,s.mul(.14,s.abs(nx)),s.mul(.085,s.abs(ny)),s.mul(.164,s.m('MAXIMUM',0,nz)),s.mul(.11,n))
    c=s.scale(s.pigment(),a)
    # Cool upper terrace, copper wash under the parapet.
    r=s.v('LENGTH',s.xyz(s.sub(u,251.),s.sub(y,292.),0))
    fire=s.mul(s.smooth(r,119.,34.),s.smooth(y,176.,287.),s.smooth(z,6.,-21.))
    c=s.addv(c,s.scale((38,17,6),fire))
    m=s.smooth(y,248.,511.)
    c=s.mix(c,(76,86,103),s.mul(.529,m))
    fog=s.mul(s.smooth(y,477.,563.),s.smooth(z,69.,-8.))
    c=s.mix(c,(92,93,110),s.mul(.252,fog))
    c=s.addv(c,s.scale((24,16,17),s.mul(s.smooth(y,473,612),s.gauss(z,3,27))))
    return s.finish(c)
def outer_walk(g,l,sd):
    label=('西' if sd<0 else '东')+'炉'
    g.part(label+' • 高架长廊')
    l.part(label+' • 长廊灯座')
    rust=(57,38,36);copper=(109,72,51);brown=(64,47,44);red=(82,54,44);dark=(37,32,36);deep=(25,23,28);cap=(47,40,44)
    # Fourteen voussoir-like deck sections. Two high piers on dry land, cantilevered in between.
    a0=-1.098;a1=.237
    def height(a):
        return -15.72+6.85*smooth(-.715,.063,a)+7.4*smooth(-.147,.268,a)
    def at(ang,r,z=0):return (r*cos(ang),447+r*sin(ang),height(ang)+z)
    def course(a,b,profile,col,n=6):
        g.loft([[at(t,r,k) for r,k in profile] for t in np.linspace(a,b,n+1)],col)
    for j in range(14):
        a=lerp(a0,a1,j/14);b=lerp(a0,a1,(j+1)/14)
        deck=[(266.,-3.2),(266.,-.721),(267.12,.033),(279.53,.033),(280.92,-1.41),(280.92,-3.81),(278.7,-4.611),(277.32,-7.4),(270.53,-7.4),(269.62,-5.76),(268.72,-4.1)]
        course(a+.00019,b-.00019,deck,tint(dark,1.+(j%3)*.052))
        for r,d in [(266.13,1),(280.752,-1)]:
            course(a+.00014,b-.0002,[(r+d*k,z) for k,z in [(-.21,-2.9),(-.19,.411),(.331,.894),(1.43,.81),(1.83,.44),(1.87,-1.21)]],cap)
            course(a,b,[(r+d*k,z) for k,z in [(.12,-2.96),(-.33,-2.86),(-.36,-2.04),(.14,-1.94)]],brown)
            course(a,b,[(r+d*k,z) for k,z in [(2.,-.49),(2.24,.11),(2.68,.11),(2.86,-.43)]],rust)
        for r in [270.06,276.81]:
            course(a,b,[(r-.45,-.34),(r-.317,.082),(r+.41,.082),(r+.464,-.64)],deep)
        aa=a+.047
        with g.at(C,aa),l.at(C,aa):
            g.prism([(271,0),(273.44,2.03),(275.83,0),(273.42,-2.21)],height(aa)-.329,height(aa)+.144,brown)
            g.prism([(272.37,0),(273.44,.988),(274.33,0),(273.42,-.966)],height(aa)+.111,height(aa)+.201,rust)
            if j%2==0:
                l.box((273.41,0,height(aa)+.221),(.337,.477,.114),(125,90,64))
        z=height(a)
        with g.at(C,a),l.at(C,a):
            g.box((273.33,0,z-4.731),(14.,2.39,2.74),dark,.53,rust)
            g.box((273.42,0,z-7.12),(10.,1.47,2.3),brown,.616,dark)
            for r in (266.63,280.07):g.box((r,0,z-.821),(2.36,2.45,2.59),dark,.417,cap)
            if j in [0,1,3,9,11,13]:
                g.tapered([(273.,0,-44.1,15.6,21.,2.4),(273.,0,-29.,12.4,14.7,1.93),(273.4,0,z-9.21,8.,7.91,1.44),(273.4,0,z-5.217,11.,12.,2.16)],dark)
                for side in (-1,1):
                    g.beam((273.4,side*2.,z-11.61),(273.4,side*11.2,z-5.7),4.467,2.64,rust,.67)
                g.box((273.4,0,-28.),(13.31,16.31,3.617),brown,.69,dark)
    # A lower run of three guide tracks fans out from the corner bastion.
    g.part(label+' • 导轨与引火灯')
    for i,r in enumerate([239.3,248.15,256.83]):
        for j in range(11):
            a=-1.123+j*.0961;b=a+.0959
            z=.38-1.35*i+1.61*smooth(-.816,-.191,a)
            course(a,b,[(r-3.57,-18.4),(r-3.47,z-2.33),(r-2.371,z-.32),(r-1.134,z+.18),(r+1.43,z+.18),(r+2.036,z-.291),(r+2.9,z-1.43),(r+3.86,z-18.6)],red if i!=1 else rust)
            course(a,b,[(r-1.32,z-1.11),(r-1.17,z+.23),(r+1.04,z+.23),(r+1.28,z-1.11)],brown)
            if i!=1 and j in [2,5,8]:
                with g.at(C,a+.021),l.at(C,a+.021):
                    zz=height(a+.021)+z
                    g.box((r,0,zz-.413),(8.738,3.74,2.71),rust,.47)
                    l.box((r,-1.12,zz+.991),(5.52,1.,.5),(119,77,52),.117)
                    g.box((r,.552,zz+.966),(6.818,2.3,.871),red,.19)
    # A socket coffer receives both bowed lanes as they turn toward the distant tower.
    g.part(label+' • 衔接斜坡与楔形支座')
    # The landing connects to the foot of the blue signal houses.
    g.prism([(209.,-36.),(209.,11.3),(218.,9.41),(226.,5.78),(239.,-1.47),(257.,-4.3),(273.,-6.8),(285.,-9.41),(287.,-37.)],404.,454.,cap,'Y')
    g.prism([(217.,-21.),(219.,6.41),(229.,1.11),(252.,-3.4),(269.,-8.34),(282.,-12.3),(277.,-31.)],393.,417.,dark,'Y')
    causeway(g,l,sd)
    with g.at(C,.197):
        g.tapered([(269.,0,-31.,41.,51.,8.),(269.,0,-11.,38.,43.,7.),(269.,0,-5.51,33.,28.,4.11),(269.,0,-3.,27.,19.,3.167)],cap)
        g.box((269.,0,-3.21),(33.67,18.34,2.73),dark,.74,brown)


def signal(g,l,sd):
    label=('西' if sd<0 else '东')+'港'
    g.part(label+' • 落霞环阶');l.part(label+' • 边界灯')
    ash=(59,56,69);stone=(81,63,69);copper=(127,78,66);coral=(142,86,72);pale=(173,98,78);black=(44,45,55)
    # Concentric steps carry the signal house above the dark wall, inset raised ribs
    # come out of the cap, leaving alternating narrow treads open to the sky.
    center=(349.,656.,0.)
    with g.at(center),l.at(center):
        g.cyl((0,0,-11.67),120.,24.,ash,124,114.)
        for i,(r,z,c) in enumerate([(113.,.173,stone),(106.,1.48,copper),(95.,.97,ash),(87.,1.62,stone),(78.,1.68,copper),(55.,3.17,stone),(41.,4.594,copper)]):
            g.ring((0,0,z-1.81),r,6.131,4.5,c,93)
            g.ring((0,0,z+.3),r-2.4,.733,1.036,copper if i%2==1 else black,93)
        for i in range(30):
            a=tau*i/30
            with g.at(a=a),l.at(a=a):
                g.box((101.,0,1.76),(12.4,1.13,1.623),stone,.275)
                if i%3==2:
                    g.box((102.,0,2.41),(5.62,5.,2.721),ash,.715)
                    l.box((102.,0,3.857),(2.53,2.11,.931),(177,127,109),.393)
    g.part(label+' • 暮色引航塔')
    # Lift the three feet over the coping and extend a plinth under the entire spire.
    with g.at((392.,694.,1.661),-.188),l.at((392.,694.,1.661),-.188):
        g.cyl((0,0,-4.),35.,14.,ash,27,29.)
        g.cyl((0,0,2.1),27.,5.,stone,30,23.87)
        for i in range(18):
            with g.at(a=i*tau/18):
                g.box((26.72,.0,3.57),(4.67,3.21,2.11),ash,.361)
                g.box((27.34,0.,4.347),(4.73,1.374,.727),copper,.122)
        for i in range(4):
            g.ring((0.,0.,.3+.91*i),36.11-2.414*i,2.831,1.61,copper if i==3 else stone,82)
        g.ring((0,0,4.25),24.,2.18,1.7,copper,42)
        g.tapered([(0,0,3.,29.,33.,4.),(0,0,6.71,22.,27.,3.6),(0,0,9.,15.,17.,3.),(0,0,13.71,10.3,11.,1.43)],stone)
        # The mast is one asymmetrical blade, inclined to the chest. Thin copper battens
        # step around the leading edge, a smaller vane and two fenders flank its roots.
        g.tapered([(-2.,0,5.7,14.,12.,2.11),(-.6,0,14.8,8.,9.,1.33),(.4,0,23.31,6.1,7.,.86),(2.,0,31.7,5.33,5.6,.76),(3.4,.21,34.,4.91,5.1,.61),(5.,.41,40.9,2.38,3.6,.34)],copper)
        g.prism([(-11.,5.71),(-4.,11.3),(-2.,23.3),(5.7,39.7),(4.32,23.),(5.12,18.11),(7.,6.21)],-.67,3.61,stone,'Y')
        g.prism([(2.,6.21),(1.29,17.8),(.83,25.7),(5.49,39.1),(4.52,24.),(4.41,10.61)],-4.3,-3.34,coral,'Y')
        g.beam((-3.01,-5.47,9.16),(3.1,-3.31,33.74),1.157,1.2,pale,.267)
        g.box((3.49,-.51,31.213),(7.81,8.2,1.78),coral,.443)
        g.box((2.48,-.34,29.893),(6.21,7.1,.77),stone,.216)
        l.box((4.63,-3.813,30.501),(1.9,1.26,.897),(165,108,95))
        for i,x in enumerate([-15.1,-9.17,10.87,16.3]):
            ht=[24.36,17.1,14.56,16.16][i]
            y=[-1.13,-1.27,-5.72,-1.53][i]
            g.tapered([(x,y,2.44,6.,8.,.78),(x+1.73,y,ht*.667,4.11,6.,.73),(x+3.31,y,ht,1.71,2.14,.26)],copper if i<2 else coral)
            g.box((x,y-3.331,7.71),(1.326,1.33,7.7),stone,.216)
            g.beam((x-1.53,y-3.67,4.46),(x+2.71,y-2.47,ht-.716),.71,.83,coral,.134)
        g.prism([(-22.,3.17),(-13.11,5.33),(-4.1,22.11),(-4.2,6.11),(13.7,4.71),(8.1,2.31)],-1.34,4.19,stone,'Y')
        for i in range(4):
            g.arc((0,0,3.44),[(18.,-1.),(20.,1.36),(20.6,2.),(22.,2.),(22.7,1.54),(24.,.21),(24.,-2.)],copper,14,tau*i/4+.016,tau*(i+1)/4-.014)
def build_quay(col,m):
    g=Geo(col,patina(),'环廊 • 悬空步道及引航塔')
    l=Geo(col,m['lit'],'环廊 • 刻度')
    h=[]
    for sd in (-1,1):
        with g.at(scale=(sd,1,1)),l.at(scale=(sd,1,1)):
            outer_walk(g,l,sd);signal(g,l,sd)
        h.extend([((sd*345.,480.,8.),104.,(59,32,32),(1.393,1.41,.427)),
                  ((sd*310.,505.,5.),86.,(57,31,29),(1.146,1.22,.21)),
                  ((sd*244.,438.,-4.),43.,(53,26,23),(1.116,1.35,.624))])
    g.finish();l.finish()
    glow_geo(col,m['glow'],'海市 • 暮色暖辉',h)


def settle(col):
    # A continuous camber joins the wedge-shaped voussoirs into the dipped side
    # galleries. Deform the matching stone and light chases in the same coordinates.
    def smoothv(a,b,x):
        u=np.clip((x-a)/(b-a),0,1)
        return u*u*(3.-2.*u)
    for ob in list(col.all_objects):
        if ob.type!='MESH' or not (ob.name.startswith(('西弧','东弧','环井 • 斜石肩墙','环井 • 弧形剧场','反应堆 • Radiant'))):continue
        v=ob.data.vertices
        p=np.empty(len(v)*3,dtype=np.float32)
        v.foreach_get('co',p)
        q=p.reshape(-1,3)
        x,y,z=q.T;u=np.abs(x)
        profile=smoothv(39.,74.,u)*smoothv(187.,93.,u)
        # Preserve the platform below the high tower and the lower apron.
        apron=smoothv(188.,245.,y)*smoothv(406.,330.,y)
        hem=smoothv(-38.,-6.,z)
        z-=12.78*profile*apron*hem
        v.foreach_set('co',p)
        ob.data.update()
def east_balcony(g,l,sd):
    label=('西' if sd<0 else '东')+'港'
    g.part(label+' • 琉璃横廊')
    l.part(label+' • 天台航灯')
    mist=(87,136,178);ice=(91,153,213);slate=(47,78,109);deep=(34,54,76);glass=(75,137,198);smoke=(62,99,141)
    # Split the long wedge into eight independently capped parapet blocks.
    def aa(x):
        t=(x-84)/91
        return (x,571.-42.*t-61.*t*t,25.64-3.44*t-4.61*t*t)
    def sweep(profile,t0,t1,c,steps=5):
        rows=[]
        for x in np.linspace(t0,t1,steps+1):
            x,y,z=aa(x)
            rows.append([(x,y+dy,z+dz) for dy,dz in profile])
        g.loft(rows,c)
    sweep([(-13.,-16.2),(-12.4,-3.7),(-9.,-2.1),(7.,-2.),(11.,-4.),(11.,-19.),(6.,-22.),(-8.,-21.)],85.,176.,slate,42)
    for j in range(9):
        a=84.+j*10.;b=a+10.
        sweep([(-14.,-12.),(-13.,-1.),(-12.,-.16),(1.,-.16),(8.,-1.8),(8.,-15.),(-4.,-16.)],a+.13,b-.11,tint(glass,.942+.028*(j%3)))
        sweep([(-14.6,-12.06),(-14.55,-11.02),(-12.8,-10.82),(-12.2,-15.7),(-14.,-15.6)],a+.13,b-.041,deep)
        sweep([(-13.,-.774),(-12.8,.571),(-11.8,1.12),(-3.,1.27),(1.,.771),(1.,-2.8),(-12.,-2.31)],a+.1,b-.063,ice)
        sweep([(-12.77,.58),(-12.7,1.32),(-12.,1.71),(-10.41,1.75),(-10.12,.53)],a+.17,b-.64,smoke)
        if j%2==0:
            x,y,z=aa(a+4.8)
            with g.at((x,y,z),-.81),l.at((x,y,z),-.81):
                g.tapered([(0,.0,-5.,7.31,9.,1.41),(.0,0,2.53,6.61,6.7,1.11),(.0,0,3.17,5.8,6.11,.654),(0.,.4,5.2,4.17,3.741,.686)],slate)
                l.box((-.27,-2.91,3.71),(2.88,1.31,1.411),(186,127,109),.313)
                g.box((0,-.6,4.78),(3.77,4.9,.86),deep,.211)
    # Lower dogleg which holds the lamp over the gallery.
    g.prism([(127.,407.),(141.,399.),(176.,402.),(182.,419.),(156.,427.),(140.,427.)],-14.21,-8.31,slate)
    g.prism([(123.,401.),(143.,389.),(161.,390.),(169.,396.),(145.,406.),(129.,406.)],-13.3,-6.71,smoke)
    g.beam((143.,404.,-5.31),(165.,401.,-5.13),3.21,2.184,glass,.67)
    g.box((155.,404.,-6.64),(9.43,16.12,1.53),ice,.271)
    g.part(label+' • 双拱下阶')
    # Curved cheek beneath the lunette, highest next to the vertical rib.
    rows=[(75.,384.,1.66),(81.,391.,3.34),(86.,402.,6.28),(92.,408.,7.39),(99.,420.,10.81),(107.,427.,14.),(114.,432.,19.),(119.,433.,20.)]
    profile=[(.0,.0,-24.),(.0,.0,-1.63),(1.,0.,-.3),(4.,.0,.42),(7.,1.,.0),(9.,1.,-1.64),(17.,-2.,-3.41),(26.,-18.,-20.),(23.,-22.,-26.),(6.,0.,-27.)]
    g.loft([[(x+dx,y+dy,z+dz) for dx,dy,dz in profile] for x,y,z in rows],
        [co for _ in rows[:-1] for co in (deep,slate,smoke,mist,slate,slate,smoke,deep,deep,deep)]+[deep,slate],mode='faces')
    for i,(x,y,z) in enumerate(rows[1:7]):
        g.beam((x+4.,y-2.,z-.38),(x+9.74,y-9.,z-8.14),3.81,2.741,slate,.41)
        g.beam((x+9.7,y-9.,z-8.13),(x+17.21,y-23.1,z-22.16),3.96,2.86,slate,.413)
        g.beam((x+13.,y-11.47,z-8.74),(x+20.44,y-24.,z-21.83),1.1,1.36,mist,.271)
def arch_head(g,l):
    g.part('中庭 • 弧形滴水与银阶')
    l.part('中庭 • 中轴锚灯')
    # Thin crescent of polished stone leading up to the central dial.
    p=(0.,415.,0.)
    for i in range(7):
        r=29.71+i*5.155
        v=1.63-i*1.27
        a=-pi/2-asin(25/r);b=-pi/2+asin(25/r)
        g.arc(p,[(r-3.4,-19.),(r-3.2,v-.74),(r-2.71,v-.05),(r+2.41,v+.11),(r+2.9,v-.46),(r+3.32,v-1.8),(r+3.54,-17.1)],(157,164,172) if i%2 else (186,183,178),27,a,b)
        if i in (0,1,3,5):
            l.arc(p,[(r,v-.08),(r+.31,v+.43),(r+2.51,v+.43),(r+2.71,v+.2),(r+2.83,v-1.31),(r+2.21,v-1.34)],[(232,235,234),(221,222,222),(186,196,205),(241,240,238),(166,188,202),(209,214,214)][i],33,a,b)
    g.part('中庭 • 锚柱与束带')
    # Slender locking bar, three prongs above the cross tie and a widening sleeve below.
    for i in (-1,1):
        with g.at(scale=(i,1,1)),l.at(scale=(i,1,1)):
            g.prism([(.13,-3.8),(1.12,-3.8),(1.49,-11.41),(4.71,-15.33),(4.71,-16.63),(2.71,-16.49),(2.34,-17.48),(.21,-17.64)],314.,323.,(104,137,162),'Y')
            g.beam((1.31,315.4,-9.3),(3.17,310.37,-13.55),1.681,2.34,(86,111,139),.47)
            l.box((1.88,310.24,-13.17),(2.41,1.87,1.11),(228,230,231),.231)
            l.box((2.38,333.,-1.87),(1.28,3.71,4.11),(231,236,236),.211)
    l.box((0.,313.1,-9.11),(2.141,1.86,14.51),(236,237,237),.17)
    g.box((0.,312.,-11.92),(4.31,4.31,2.74),(127,146,163),.38)
    l.box((0.,309.33,-12.71),(2.3,2.487,1.71),(211,222,231),.16)


def causeway(g,l,sd):
    label='西' if sd<0 else '东'
    g.part(label+'炉 • 转折石道')
    l.part(label+'炉 • 石道嵌灯')
    edge=(49,51,60);iron=(44,44,50);foundation=(37,34,41);tile=(55,48,54);red=(71,55,53);trim=(74,61,60)
    # One continuous stone stringer with a tread and two low coping stones. Its
    # local normal turns through a full quadrant at the transition to the ring.
    points=[(202.17,405.33,12.38),(209.43,407.13,12.23),(217.33,409.63,11.91),
            (226.48,411.61,8.48),(236.81,414.66,4.441),(245.6,418.,2.1),
            (253.1,421.34,1.12),(259.23,424.93,.21),(265.17,429.83,-1.1),
            (269.41,435.01,-1.733),(272.37,441.63,-2.71),(273.71,449.31,-3.713),
            (273.88,457.16,-4.126),(273.737,466.86,-4.166),(272.76,476.61,-3.37),
            (271.36,485.17,-3.124),(269.11,493.13,-2.21),(266.66,503.781,-1.41)]
    rows=[]
    for i,(x,y,z) in enumerate(points):
        vx,vy,_=np.subtract(points[min(i+1,len(points)-1)],points[max(i-1,0)])
        n=hypot(vx,vy)
        rows.append((x,y,z,-vy/n,vx/n))
    def xyz(x,y,z,u,v,w,h):
        return (x+u*w,y+v*w,z+h)
    def pf(profile,a=0,b=None):
        return [[xyz(*pt,w,h) for w,h in profile] for pt in rows[a:b]]
    g.loft(pf([(-9.6,-9.41),(-9.38,-2.73),(-8.61,-1.184),(-6.,-.944),(8.21,-1.06),(9.72,-2.181),(10.117,-4.48),(9.272,-10.611),(7.237,-14.),(-4.831,-13.53)]),foundation)
    g.loft(pf([(-10.151,-3.76),(-10.14,-2.141),(-9.378,-1.817),(9.737,-1.81),(10.367,-2.68),(10.031,-3.71)]),red)
    # Divide the cap by the actual radial bisectors, inset each block in both directions.
    for i in range(len(points)-1):
        for j in (0,1):
            sign=-1 if j else 1
            p=[(w*sign,h) for w,h in [(.061,-1.861),(.063,-.151),(.374,-.014),(8.17,-.014),(8.83,-.53),(8.82,-2.34)]]
            shape=np.asarray(pf(p,i,i+2))
            a,b=shape[0],shape[1]
            g.loft([a*.993+b*.007,b*.993+a*.007],tint(tile,1.+.039*((i+j)%3)))
            p=[(w*sign,h) for w,h in [(8.1,-2.24),(8.171,-.381),(8.44,.394),(9.69,.4),(10.19,-.216),(10.17,-1.64),(9.92,-2.167)]]
            a,b=map(np.asarray,pf(p,i,i+2))
            g.loft([a*.993+b*.007,b*.993+a*.007],iron)
            p=[(w*sign,h) for w,h in [(5.72,-1.106),(5.83,.036),(6.52,.041),(6.611,-1.071)]]
            g.loft(pf(p,i,i+2),red)
        if i in (1,5,9,14):
            p=rows[i]
            a=xyz(*p,-4.21,.037);b=xyz(*p,4.21,.037)
            g.beam(a,b,1.117,.373,iron,.132)
            g.beam(xyz(*p,-2.37,.267),xyz(*p,2.37,.267),.72,.224,trim,.103)
            for side in (-1,1):
                x,y,z=xyz(*p,9.47*side,.11)
                with g.at((x,y,z),atan2(p[4],p[3])),l.at((x,y,z),atan2(p[4],p[3])):
                    g.tapered([(0,0,-3.68,4.622,3.71,.648),(.0,.0,1.42,3.33,3.11,.47),(0,0,1.96,2.44,2.64,.41)],edge)
                    l.box((.0,0.,1.87),(2.31,1.14,.312),(96,73,64),.088)
    g.part(label+'炉 • 引道悬臂')
    for i in (1,3,5,7,9,11,13,15):
        p=rows[i]
        x,y,z,u,v=p
        w=8.1 if i<10 else 9.31
        az=atan2(v,u)
        with g.at((x,y,z),az):
            g.tapered([(0.,0.,-28.63,w*2.23,7.37,1.341),(.0,.0,-17.737,w*1.441,4.53,.863),
                       (.0,.0,-11.474,w*1.657,4.87,.87),(.0,.0,-5.131,w*2.17,7.16,.77)],iron)
            g.box((.0,.0,-7.61),(2.41*w,8.737,2.61),edge,.67)
            for sign in (-1,1):
                g.beam((sign*6.317,0,-14.44),(sign*10.16,0,-4.152),2.31,2.363,red,.411)
                g.box((sign*10.,0,-4.451),(3.565,3.211,2.114),foundation,.371)
    # Two slanted breastworks receive the three guide rails on the near side of the bend.
    g.part(label+'炉 • 石道挡墙')
    for i,r in enumerate([239.3,248.15,256.83]):
        with g.at((r,391.,0)),l.at((r,391.,0)):
            g.tapered([(0,0,-23.11,7.94,24.6,.87),(0.,2.,-12.71,7.771,15.11,.94),(.0,6.37,-7.367,7.36,9.31,.8),(-.04,7.61,-5.72,6.13,6.13,1.)],tile)
            g.box((0.,2.31,-9.67),(7.11,8.77,2.333),foundation,.52)
            g.box((0.,-1.74,-9.34),(5.641,1.21,1.616),red,.241)
            if i!=1:l.box((0.,-2.431,-9.23),(3.71,.51,.437),(116,86,64),.113)
            g.beam((0,7.2,-6.38),(-1.,12.,-1.34-i*1.67),5.33,2.868,edge,.672)

