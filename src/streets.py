"""The two industrial courts below the main observatories. Service gallery, louvres and cast spandrels."""
from core import *
from atmosphere import glow_geo
shadow=(13,18,24); coal=(15,20,27); ink=(18,24,31);blue=(24,41,57); cold=(28,56,81);rim=(41,75,107);slate=(24,31,41);low=(22,23,26);copper=(59,43,37);bronze=(85,55,37)
def street_cast():
    s=Shader('风口街 • Cool enamel and bronze')
    pp=s.pos();x,y,z=s.split(pp);u=s.abs(x);nx,ny,nz=s.split(s.norm())
    n=s.noise(s.mult(pp,(1.12,.617,1.66)),.781,3,.63,.11)
    n2=s.noise(s.mult(pp,(.4,.6,.61)),.144,4,.617,.312)
    diffuse=s.add(.771,s.mul(.049,s.abs(nx)),s.mul(.082,s.abs(ny)),s.mul(.253,s.m('MAXIMUM',nz,0)))
    c=s.scale(s.pigment(),s.mul(diffuse,s.add(.879,s.mul(.127,n),s.mul(.115,n2))))
    d=s.sub(s.add(s.mul(u,.84571),s.mul(y,.53371)),221.)
    run=s.mul(s.gauss(d,-.737,21.7),s.smooth(y,84.,143.),s.smooth(z,-22.,-6.))
    c=s.addv(c,s.scale((2,28,46),run))
    hearth=s.mul(s.gauss(u,122.,74.),s.gauss(y,148.,71.),s.gauss(z,-32.,12.7))
    c=s.addv(c,s.scale((17,7,4),hearth))
    ground=s.mul(s.gauss(u,128.,59.),s.gauss(y,89.,41.),s.gauss(z,-34.,7.6))
    c=s.addv(c,s.scale((7,6.3,6.7),ground))
    shoulder=s.mul(s.smooth(y,139.,256.),s.smooth(z,-22.,9.))
    c=s.mix(c,(50,80,98),s.mul(shoulder,.27))
    gas=s.mul(s.gauss(y,184.,32.),s.gauss(u,115.,32.),s.gauss(z,-25.,12.3))
    c=s.addv(c,s.scale((25,13,6),gas))
    vent=s.mul(s.gauss(y,114.,21.),s.gauss(u,162.,13.),s.gauss(z,-12.,8.31))
    c=s.addv(c,s.scale((24,9,3),vent))
    haze=s.mul(s.gauss(z,-31.,23.),s.gauss(u,175.,86.),s.gauss(y,115.,206.))
    c=s.mix(c,(49,51,61),s.mul(.23,haze))
    return s.finish(c)
def service_span(g,l,label):
    # A diagonal cornice rises by eleven metres. Every row of warm lights sits just under the lip.
    g.part(label+' • 斜街拱担')
    l.part(label+' • 舷窗与灯孔')
    def deck(y):return -14.1+smooth(-11.,114.,y)*9.66
    for j in range(13):
        y0=-117+j*21.51;y1=y0+21.48
        cross=[]
        for y in np.linspace(y0,y1,4):
            z=deck(y)
            section=[(-23.61,z-19.7),(-23.89,z-7.56),(-23.96,z-4.53),(-24.93,z-3.83),(-24.93,z-2.26),(-23.6,z-.77),
                     (-21.67,z-.21),(-17.42,z-.093),(-14.6,z-.36),(-10.84,z-.41),(9.3,z-.009),(13.37,z-.63),(16.,z-.634),(21.,z+.113),(22.4,z-.31),(24.01,z-1.88),(24.01,z-22.11),(18.6,-37.31),(-16.7,-37.3)]
            cross.append([(x,y,h) for x,h in section])
        shades=[coal,ink,slate,shadow,blue,cold,blue,coal,slate,blue,ink,blue,slate,cold,blue,ink,coal,shadow,shadow]
        g.loft(cross,[tint(c,1.-(j%3)*.034) for i in range(3) for c in shades]+[blue,ink],mode='faces')
        z=deck(y0)
        for sign in [-1,1]:
            # Battered jambs around deep panel modules, cap and sill return at the corners.
            with g.at((0,y0,0),scale=(sign,1,1)):
                g.prism([(18,-39.1),(27.33,-39.1),(27.33,-31.71),(25.71,z-10.),(26.19,z-4.17),(23.87,z-1.49),(21.16,z-.66)],-.78,1.56,ink,'Y')
                g.box((24.64,0,z-6.53),(2.96,3.44,4.981),blue,.478)
                g.box((25.46,.12,-32.54),(6.442,5.111,3.24),low,.481)
                g.box((25.87,.12,-30.611),(5.12,4.7,1.3),coal,.37)
                g.box((24.96,.09,z-.82),(3.18,2.71,2.646),shadow,.33,blue)
        for sign in (-1,1):
            x=sign*13.4
            g.beam((x,y0,z+.161),(x,y1,deck(y1)+.22),3.861,1.777,cold,.39,blue)
            g.beam((sign*19.,y0,z+.418),(sign*19.,y1,deck(y1)+.471),2.047,1.622,blue,.38,cold)
            g.beam((sign*19.,y0,z+1.31),(sign*19.,y1,deck(y1)+1.266),.68,.36,rim,.137)
            y=y0+7.06
            g.beam((sign*5.42,y0+.13,z+.128),(sign*5.42,y1-.19,deck(y1)+.128),.647,.561,ink)
            if j%3==1:
                g.box((sign*13.71,y,deck(y)+1.19),(5.17,6.41,1.19),ink,.383)
                for q in range(4):g.box((sign*13.64,y-1.91+q*1.24,deck(y)+1.85),(3.641,.446,.496),blue)
        if j%3==1:
            for k in range(3):
                y=y0+3.81+k*4.7
                g.box((.0,y,deck(y)+.027),(9.971,4.329,.71),blue,.251,cold)
        g.beam((-24.91,y0+.09,z-3.11),(-24.91,y1-.09,deck(y1)-3.241),.544,.577,blue,.13)
        g.beam((-24.12,y0,-29.87),(-24.12,y1,-29.86),1.361,1.34,coal,.166)
    g.part(label+' • 灯楣与侧墙')
    for i,(y,z,n) in enumerate([(-85.,-23.61,5),(-62.,-25.,4),(-46.,-26.,6),(-26.,-21.87,5),(58.21,-19.7,5),(70.77,-17.46,5),(85.88,-16.01,4),(99.,-14.76,3)]):
        # Splayed glass teeth and thin iron mullions, under an overhanging grille.
        with g.at((-24.431,y,z)),l.at((-24.431,y,z)):
            g.box((.0,.0,.0),(1.33,2.+n*1.192,7.23),shadow,.51,ink)
            g.box((-.466,.0,3.184),(1.66,2.33+n*1.22,.73),slate,.21)
            g.box((-.374,.0,-3.22),(1.049,2.36+n*1.34,.66),slate,.21)
            for k in range(n):
                t=(k-(n-1)*.5)*1.346
                h=2.18-abs(k-(n-1)*.5)*.27
                g.prism([(t-.49,-h-.68),(t-.671,h+.331),(t+.137,h+.43),(t+.68,h-.42),(t+.49,-h-.81)],-.96,-.21,(38,31,29),'X')
                l.prism([(t-.331,-h),(t-.344,h),(t+.045,h+.13),(t+.336,h-.42),(t+.336,-h)],-1.14,-.936,tint((168,114,74),.911+.046*(k%3)),'X')
                g.box((-1.03,t-.046,h+.556),(.6,.44,.792),bronze,.089)
    for i,(y,z,r) in enumerate([(45.31,-21.31,1.87),(49.74,-20.55,1.76),(104.67,-14.76,1.821),(-92.,-25.,1.133)]):
        with g.at((-25.3,y,z)),l.at((-25.3,y,z)):
            g.cyl((-.71,0,0),r*1.436,2.41,coal,12,r*1.261,axis='X')
            g.cyl((-2.04,0,0),r*1.174,.664,copper,16,axis='X')
            g.cyl((-2.37,0,0),r*1.014,.471,ink,16,axis='X')
            l.cyl((-2.69,0,0),r*.878,.364,(155,102,62),12,axis='X')
            for j in range(6):
                a=j*tau/6
                g.cyl((-2.47,r*1.111*cos(a),r*1.111*sin(a)),r*.081,.176,bronze,6,axis='X')
    g.part(label+' • 平台梁与止挡')
    for x,y,h in [(-19.11,30.,7.),(-21.,39.46,13.11),(16.,37.66,12.77),(15.42,55.,7.),(-14.61,-40.,6.839),(14.12,91.,8.77),(14.71,-44.,5.71)]:
        z=deck(y)
        g.tapered([(x,y,z-2.,5.88,8.21,.671),(x,y,z+2.,4.717,6.116,.571),(x,y-.72,z+h*.61,3.811,3.3,.476),(x,y-1.47,z+h,1.631,2.514,.316)],slate)
        g.prism([(x-1.53,z+1.81),(x-1.06,z+h*.832),(x+.27,z+h-1.441),(x+.64,z+h-2.213),(x+1.418,z+1.467)],y-2.197,y-.431,ink,'Y')
    for k in [53.,61.,90.]:
        z=deck(k)
        g.box((-.2,k,z+.521),(18.,4.67,2.03),slate,.432,blue)
        g.box((-.61,k,z+1.677),(7.71,3.011,.613),blue,.11,cold)
        g.box((5.18,k,z+1.623),(2.114,5.71,.93),coal,.243)
    for x in (-8.,8.):
        g.beam((x,60.,deck(60.)+1.56),(x,91.,deck(91.)+2.421),1.871,1.334,ink,.318)
        g.beam((x,60.,deck(60.)+2.137),(x,91.,deck(91.)+2.98),.527,.728,blue,.23)
def chancel(g,l,label):
    # Mark the change in axis from arc to the gallery and close the end of the old street.
    g.part(label+' • 高台桥头')
    with g.at((115.83,233.37,0.),.47),l.at((115.83,233.37,0.),.47):
        g.tapered([(0,0,-38.,52.,54.,6.1),(0,0,-24.,48.17,48.,5.91),(0,0,-13.12,38.81,38.1,4.63),(0,0,-9.3,35.8,28.47,5.22)],ink)
        g.prism([(-21.4,-8.1),(-16.4,-18.2),(2.,-21.21),(13.38,-18.9),(19.86,-14.36),(18.414,.0),(.31,9.11),(-18.1,3.19)],-11.06,-7.11,coal)
        g.prism([(-22.14,-7.1),(-17.2,-18.81),(1.6,-22.03),(14.13,-19.3),(21.,-14.77),(18.703,1.71),(.0,9.816),(-18.33,4.64)],-7.71,-6.03,cold)
        g.tapered([(0.,0.,-9.61,24.51,28.73,3.01),(0.,-.87,-4.3,22.3,23.36,2.71),(0.,-1.43,-1.91,15.41,18.37,2.3),(0.,-1.93,2.23,7.66,9.411,1.1),(.0,-2.96,5.39,4.06,5.426,.667)],coal)
        g.box((.0,-2.93,5.42),(3.94,5.16,1.11),blue,.24)
        for j in (-1,1):
            g.prism([(2.11*j,3.01),(4.84*j,2.75),(6.11*j,-.4),(13.5*j,-3.91),(15.31*j,-7.46),(.0,-7.36)],-8.47,7.87,slate,'Y')
            g.beam((6.2*j,-8.76,-2.67),(3.11*j,-5.93,2.48),1.61,1.781,ink,.367)
            g.box((j*13.,-10.61,-7.11),(1.681,11.73,1.31),blue,.241)
        for j in range(5):
            g.box((-.76+j*1.311,-10.741,-2.06),(.567,2.39,2.412),ink,.176)
    # The secondary head stands out in front, with a circular window facing the square.
    with g.at((110.361,198.,-11.711)),l.at((110.361,198.,-11.711)):
        g.tapered([(-1.,1.,-26.41,24.16,40.91,2.64),(-1.,.0,-20.,21.,36.71,2.91),(-1.,.0,-2.,14.816,24.21,1.61),(0.,1.,1.56,13.56,22.4,1.611)],ink)
        g.prism([(-7.61,1.33),(-5.21,6.3),(-2.36,8.41),(1.23,9.03),(6.37,5.03),(10.66,1.21),(8.77,-2.2),(-8.711,-2.2)],-7.21,12.7,blue,'Y')
        g.box((-1.,-11.16,-6.37),(12.38,6.117,13.11),coal,.61)
        for side in (-1,1):
            g.box((side*5.47,-13.14,-6.3),(1.733,4.11,13.91),slate,.44)
            g.beam((7.41*side,-8.,-.4),(9.31*side,-10.7,-16.81),1.431,2.417,shadow,.276)
        for i,(y,r,c) in enumerate([(-14.21,3.41,low),(-14.641,3.11,ink),(-14.89,2.71,bronze),(-15.1,2.426,shadow)]):
            g.cyl((0,y,-6.44),r,.74,c,16,axis='Y')
        l.cyl((0,-15.61,-6.44),1.981,.618,(149,99,59),14,axis='Y')
        g.box((0,-15.71,-10.631),(11.1,5.71,2.44),slate,.576)
        g.box((0,-17.43,-12.06),(8.632,3.31,1.261),ink,.29)
        l.box((0,-17.42,-12.744),(6.81,1.64,.366),(147,96,52),.137)
        for k in range(4):
            g.box((-6.+k*3.27,-11.,.671),(1.21,3.611,2.717),shadow,.218)
def ring_mast(g,l,label):
    g.part(label+' • 内侧天线座')
    with g.at((142.4,202.16,-5.21)),l.at((142.4,202.16,-5.21)):
        g.cyl((0,0,-7.),8.76,12.621,ink,10,6.877)
        g.cyl((0,0,-1.217),6.89,2.46,slate,12,5.337)
        g.cyl((0,0,.31),5.26,.86,coal,16)
        g.cyl((0,0,2.913),3.74,5.44,ink,10,1.834)
        g.cyl((0,0,6.71),1.916,10.7,ink,8,1.061)
        g.cyl((0,0,8.21),2.09,1.91,slate,10,1.822)
        g.cyl((0,0,11.777),1.27,1.42,blue,8,1.12)
        for j in range(5):
            with g.at(a=j*tau/5):
                g.beam((1.61,0,4.411),(4.,0,-.634),1.31,1.331,blue,.124)
                g.box((4.22,0,-.766),(3.,1.37,1.777),cold,.352)
        g.ring((0,0,6.731),7.119,1.1,.781,blue,32,-2.521,1.53)
        g.ring((0,0,5.146),10.11,1.48,1.11,ink,42,.621,4.371)
        g.ring((0,0,6.052),9.841,.49,.329,cold,32,.654,4.347)
        for a in (1.,2.82):
            with g.at(a=a):g.box((5.,0,5.4),(10.11,1.16,.967),ink,.26)
        for a in (-1.,.474):
            with g.at(a=a):g.box((3.51,0,6.63),(7.27,.88,.721),blue,.174)
        l.ring((0,0,6.8),7.52,.43,.27,(43,113,158),8,-2.42,-1.781)


def forecourt(g,l,label,h,sd):
    g.part(label+' • 旧排气道')
    # A curving trench wraps around the paired turbine vents.
    with g.at((130.73,95.,-33.01),-.174),l.at((130.73,95.,-33.01),-.174):
        g.cyl((0,0,-.47),26.23,2.33,low,44,24.11)
        for i in range(15):
            a=i*tau/15;b=a+tau/15
            g.arc((0,0,-.12),[(9.67,.11),(10.76,1.817),(19.44,2.14),(20.37,1.7),(22.76,1.1),(24.41,-1.21),(18.,-2.1)],tint((32,33,41),1.-(i%3)*.08),6,a+.012,b-.014)
            if i%3!=2:
                g.arc((0,0,1.356),[(13.15,0),(13.64,1.164),(15.94,1.34),(18.11,.99),(18.76,-.13)],ink,5,a+.04,b-.061)
            with g.at(a=a):
                g.box((16.13,0,1.941),(11.28,.93,1.671),coal,.276)
                g.cyl((21.33,0,2.346),.561,.782,slate,7)
        for r,w,z,h0,c in [(24.21,1.21,.11,.873,ink),(20.,.661,1.91,.88,coal),(10.11,1.47,2.116,2.21,ink),(8.217,1.291,2.547,1.31,blue),(6.611,1.913,2.677,2.71,shadow)]:
            g.ring((0,0,z),r,w,h0,c,45)
        g.cyl((0,0,1.64),6.67,4.217,ink,12,5.311)
        g.part(label+' • 牙形平衡板')
        # A gently curving cantilever sprung at the oblique axis.
        curves=[(4.93,-2.1,38.17,2.17,1.41),(4.6,-1.46,36.17,2.79,1.77),(3.8,-1.34,34.,2.871,2.431),(2.71,-1.27,31.9,3.22,2.347),(1.52,-.728,27.4,3.67,3.71),(.81,-.621,22.317,4.01,3.731),(-.61,-.62,17.11,4.7,4.17),(-2.96,-.74,12.33,5.71,5.41),(-7.111,-1.546,8.17,6.24,6.81),(-14.92,-3.81,5.66,7.21,7.57),(-25.44,-7.2,4.31,6.12,7.13),(-32.71,-9.47,3.41,5.23,6.31),(-39.81,-11.31,2.11,2.97,4.21),(-43.11,-12.24,1.17,1.11,2.01)]
        rows=[]
        for x,y,z,w,d in curves:
            rows.append([(x+dx*w,y+dy*d,z+dz*w) for dx,dy,dz in [(-.436,-.29,.349),(-.37,-.47,.28),(.29,-.461,-.064),(.43,-.27,-.61),(.64,.11,-.87),(.41,.47,-.41),(-.42,.46,.174),(-.53,.07,.411)]])
        g.loft(rows,[c for j in range(len(rows)-1) for c in [cold,blue,coal,ink,shadow,blue,rim,cold]]+[blue,slate],mode='faces')
        g.path([r[0] for r in rows],.323,(52,106,153),6)
        g.path([r[2] for r in rows[4:]],.293,slate,5)
        g.tapered([(1.713,0,3.,11.716,8.246,1.426),(1.11,0,8.,8.441,7.328,1.22),(1.11,0,16.871,4.86,5.33,.81),(2.41,0,26.,3.13,4.722,.497),(3.11,.0,32.2,1.311,1.61,.226)],shadow)
        g.tapered([(-20.,-5.67,-.71,28.,9.13,1.47),(-20.16,-5.71,2.66,25.1,6.77,1.),(-17.43,-4.31,4.31,13.611,4.91,.63)],ink)
        g.prism([(-16.34,.12),(-14.82,4.13),(-7.21,7.161),(-1.61,17.31),(.0,12.01),(-3.367,3.41),(-7.62,1.76)],-3.41,2.,coal,'Y')
        for i in range(3):
            x,y,z,*_=curves[8+i]
            g.box((x-1.,y+.61,z+1.41),(2.23,6.72,2.416),ink,.29,cold)
            g.box((x-1.,y+.61,z+2.714),(1.47,4.711,.39),blue,.113)
        # Supports, small moving light source, two open tracking arcs.
        for j in range(2):
            z=27.91+j*3.17
            g.cyl((1.91,-.913,z),2.367,1.921,ink,8,2.07)
        for k,z,r,w,a,b,c in [(0,28.223,9.82,1.171,-1.77,1.681,ink),(1,29.44,7.33,.93,.872,4.63,blue),(2,28.74,5.71,.68,-1.31,1.93,coal)]:
            g.ring((1.641,-.61,z),r,w,.861,c,28,a,b)
            for u in [a+.011,b-.011]:
                with g.at((1.641,-.61,z),u):g.box((r,0,0),(w*1.34,1.36,1.27),slate,.236,cold)
            with g.at((1.641,-.61,z),(a+b)*.5):g.box((r*.5,0,0),(r,.843,.771),c,.18)
        l.ring((1.641,-.61,29.721),7.341,.623,.41,(41,129,171),9,2.353,3.714)
        g.beam((3.2,-.41,34.37),(.1,-.1,36.16),.883,.97,ink,.2)
        l.orb((.0,0,36.41),.431,(117,207,240),10,5)
        g.part(label+' • 外侧检修阀')
        for x,y in [(-21.,-7.67),(-27.51,-9.776)]:
            g.cyl((x,y,3.39),2.15,5.387,ink,12,1.976)
            g.cyl((x,y,5.8),2.321,.789,slate,12)
            g.cyl((x,y,6.41),1.314,1.474,shadow,12)
            g.ring((x,y,7.141),1.567,.564,.693,slate,12)
            for j in range(3):
                g.box((x,y-1.413,4.47+j*.571),(1.221,.211,.317),blue)
    g.part(label+' • 槽轨与埋管')
    for i in range(2):
        rr=[]
        for j in range(30):
            u=j/29.;t=2.94+u*.918
            x=181.3+(86.61-6.48*i)*cos(t)
            y=154.+(86.61-6.48*i)*sin(t)
            z=-33.13+.33*i
            rr.append([(x+cos(t)*k,y+sin(t)*k,z+v) for k,v in [(-1.19,-1.14),(-1.19,.4),(-.78,.75),(.73,.75),(1.16,.376),(1.16,-1.11)]])
            if j%3==0:g.box((x,y,z+.817),(3.111,1.633,.666),ink,.19)
        g.loft(rr,shadow)
        g.path([r[2] for r in rr],.231,slate,5)
    # Recessed kerb following the end of the access road.
    road=[(73.,150.,-33.12),(84.,150.,-32.973),(95.,153.,-32.79),(104.,157.,-32.69),(114.,159.,-32.61),(126.,160.,-32.76),(135.,165.,-32.79)]
    g.loft([[(x,y+dy,z+dz) for dy,dz in [(-2.7,-1.7),(-2.47,.411),(-2.08,.731),(-1.583,.811),(-1.3,.36),(.81,.29),(1.311,.711),(2.41,.64),(2.51,-1.934)]] for x,y,z in road],low)
    for off in [-1.68,1.578]:
        g.path([(p[0],p[1]+off,p[2]+.68) for p in road],.348,copper,6)
    for i in range(9):
        with g.at((80.1+i*6.17,151.+i*1.51,-32.611),.24):
            g.box((.0,0,0),(.671,4.91,1.41),ink,.137)
    for x,y in [(111.7,166.8),(106.41,173.91)]:
        for r,z,d,c in [(2.07,-33.141,2.981,coal),(1.71,-31.56,.84,slate),(1.441,-30.3,1.854,low),(1.84,-29.41,.641,ink),(1.62,-29.071,.329,copper)]:
            g.cyl((x,y,z),r,d,c,12)
        g.cyl((x,y,-28.91),1.061,.211,shadow,12)
        for j in range(3):g.box((x-.47+j*.46,y,-28.71),(.144,1.931,.181),ink)
        g.beam((x,y,-32.76),(x+3.6,y+3.7,-33.06),1.24,1.23,slate,.217)
    g.part(label+' • 路标')
    l.part(label+' • 引路灯')
    for j in range(10):
        # Curve leading from the north-west to the front of the square.
        x=88.661+j*2.421;y=149.61-3.11*j+.073*j*j
        g.box((x,y,-32.39),(1.33,1.46,2.81),ink,.271)
        g.cyl((x,y,-31.21),.67,1.31,bronze,8,.56)
        l.orb((x,y,-30.322),.733,(188,127,67),9,4,(.914,.96,1.083))
        if j%3==0:h.append(((x*sd,y,-30.1),2.91,(58,32,14),(.93,1.07,.71)))
    # The low ledges follow the wheel track down toward the entrance.
    for i,(x,y) in enumerate([(83.13,74.),(129.,46.21),(159.8,38.1),(97.12,86.3),(110.,55.)]):
        with g.at((x,y,-33.61),.314+i*.17),l.at((x,y,-33.61),.314+i*.17):
            g.box((.0,0,0),(17.,11.,2.13),ink,.51)
            g.box((-.84,0,1.57),(12.631,8.7,1.917),coal,.544)
            g.prism([(-6.331,-3.61),(-1.44,-5.74),(4.61,-5.78),(7.381,-3.171),(7.38,1.44),(3.31,5.13),(-6.48,5.11)],2.33,3.01,slate)
            g.box((0,0,3.88),(6.77,4.93,1.991),low,.49)
            for k in range(5):
                g.box((k*1.177-2.421,-.411,4.86),(.44,3.318,.691),ink,.116)
            if i==0:
                g.cyl((.0,-3.61,3.46),1.671,1.467,low,9,axis='Y')
                l.cyl((.0,-4.61,3.46),1.287,.66,(173,112,65),10,axis='Y')
            else:
                l.box((0,-4.01,2.31),(1.67,.37,.43),(97,66,47))
    # Staggered ribs along the wall below the lamp.
    for j in range(3):
        g.beam((109.+1.86*j,146.,-33.14),(83.+1.961*j,118.,-33.14),1.19,1.16,low,.28)
        g.beam((83.+1.961*j,118.,-33.14),(67.+1.81*j,109.61,-33.14),1.23,1.267,ink,.267)


def late_steam(col):
    # Rounded, closed plumes; noise moves upward in world coordinates. Falls off at the vent and at the top.
    s=Shader('低压排气 • Rising steam')
    p=s.pos();x,y,z=s.split(p);n=s.facing();u=s.abs(x)
    off=s.anim('蒸汽漂移',[(2,.0),(57,54.1)])
    q=s.xyz(s.add(u,s.mul(.15,off)),y,s.sub(z,off))
    a=s.noise(s.mult(q,(1.91,1.8,1.21)),.343,4,.717,.443)
    t=s.noise(s.mult(q,(2.64,2.9,.398)),.421,3,.611,.31)
    strength=s.mul(s.sat(s.add(s.mul(1.35,t),s.mul(1.71,a),-1.13)),s.pow(n,1.41),s.inv(s.source('ShaderNodeNewGeometry','Backfacing')))
    taper=s.ramp(s.smooth(z,-28.3,-16.8),1.,.23)
    c=s.mix((60,67,79),(139,135,124),s.smooth(y,112.,166.))
    g=Geo(col,s.finish(c,s.mul(strength,taper,.816),True),'排气 • Spindrift')
    for sd in [-1,1]:
        for j,(x,y,z,d,w) in enumerate([(111.7,166.8,-28.7,14.72,1.48),(106.41,173.91,-28.77,16.764,1.26),(107.78,82.51,-26.1,13.31,1.73),(162.71,44.21,-30.81,10.117,1.663)]):
            rings=[]
            for t in np.linspace(0,1,21):
                r=(.43+.717*t)*w
                u=x+1.66*t+1.54*t*sin(9.601*t+6.871*j)
                v=y-1.17*t+2.14*t*cos(t*7.62+1.93*j)
                rings.append([((u+cos(phi)*r)*sd,v+sin(phi)*r,z+d*t) for phi in np.arange(0,tau,tau/10)])
            g.loft(rings,(68,63,53))
    g.finish(True)
def beams(col):
    s=Shader('热风 • Sidereal pools')
    c=s.pigment();n=s.facing()
    a=s.sat(s.mul(s.pow(n,1.33),s.inv(s.source('ShaderNodeNewGeometry','Backfacing'))))
    q=s.noise(s.pos(),.42,2,.62,.3)
    mat=s.finish(c,s.mul(a,s.add(.45,s.mul(q,.7))),True)
    g=Geo(col,mat,'检修街 • 楣灯散射')
    for sd in (-1,1):
        with g.at(scale=(sd,1,1)):
            for p,v,r,c in [((110.61,179.77,-24.33),(-.487,-1.,-.743),7.443,(99,83,61)),((141.3,151.27,-22.41),(-1,-.17,-.489),4.441,(84,46,24)),((139.03,154.37,-21.89),(-1,-.217,-.476),4.4,(79,42,27)),((132.71,162.61,-21.841),(-1,-.31,-.571),4.871,(78,69,66)),((113.1,186.71,-16.),(-1,-.41,-.74),6.87,(49,54,64))]:
                v=Vector(v).normalized()
                with g.at(p,mat=v.to_track_quat('Z','Y').to_matrix()):
                    rings=[];colors=[]
                    for t in np.linspace(0,1,12):
                        z=t*29.41;rr=1.06+r*t**.931
                        rings.append([(rr*cos(a),rr*sin(a),z) for a in np.linspace(.0,tau,11,endpoint=False)])
                        colors.extend([tint(c,(1.-t)**.71)]*11)
                    g.loft(rings,colors,caps=False,mode='points')
    g.finish(True)

def build_streets(col,m):
    g=Geo(col,street_cast(),'飞廊 • Cast galleries')
    l=Geo(col,m['lit'],'机房 • Window slots')
    h=[]
    for sd in [-1,1]:
        label='西街' if sd<0 else '东街'
        with g.at(scale=(sd,1,1)),l.at(scale=(sd,1,1)):
            with g.at((183.,124.,0),.563,scale=(.82,1,1)),l.at((183.,124.,0),.563,scale=(.82,1,1)):
                service_span(g,l,label)
            chancel(g,l,label)
            ring_mast(g,l,label)
            forecourt(g,l,label,h,sd)
        h.extend([((sd*120.,148.71,-29.43),44.,(61,34,22),(1.941,1.387,.42)),
                  ((sd*131.,98.,-23.66),32.,(32,32,46),(1.31,1.19,.41)),
                  ((sd*158.,68.,-26.87),54.,(47,26,14),(1.813,1.21,.341)),
                  ((sd*163.,119.,-18.47),24.,(41,27,18),(1.31,1.17,.741)),
                  ((sd*112.,174.,-28.67),18.,(57,39,21),(1.444,1.3,.54))])
    g.finish();l.finish()
    glow_geo(col,m['glow'],'天桥 • Low reflected light',h)
    late_steam(col)
    beams(col)

