from core import *
from atmosphere import mineral,directional
def cargo_shader(rev=False):
    s=Shader('悬空货箱 • Blackened brass / Automaton')
    d=s.dist();x,y,z=s.split(s.pos())
    u,v,w=s.split(s.source('ShaderNodeTexCoord','Object'))
    nx,ny,nz=s.split(s.norm())
    c=directional(s,mineral(s,s.pigment(),1.5,9.9),.43,.22,.52)
    edge=s.pow(s.inv(s.facing()),3)
    c=s.addv(c,s.scale((19,22,27),edge))
    # Celadon bounce from the lifting field
    field=s.mul(s.gauss(w,.387,.114),s.gauss(u,0,.41),s.gauss(v,0,.41),s.smooth(nz,-.15,.45))
    blink=s.anim('冷暖交替 • Passage',[(2,0),(65,.02),(69,0),(71,.23),(72.46,.98),(73.53,1),(74.96,.84),(75.7,.09),(82,.45),(85.5,.08),(93,.12),(104,1),(111,.82),(115,0),(136,0),(144.5,.07),(149,.06)])
    warm=s.mul(blink,s.add(.16,s.mul(.72,s.abs(nx)),s.mul(.25,s.abs(nz))))
    c=s.addv(c,s.scale((15,7,3),warm),s.scale((25,57,79),field))
    steel=s.anim('蓝光 • Vault',[(2,0),(81,0),(85,1),(92,0),(111,0),(115,.73),(127,.86),(133,1),(139,.51),(147,.81)])
    c=s.addv(c,s.scale((0,11,23),steel))
    shadow=s.mul(.73,s.gauss(w,-.014,.23),s.smooth(d,6,1.5),s.inv(blink))
    c=s.scale(c,s.sub(1,s.mul(shadow,.32)))
    fog=s.sub(1,s.m('EXPONENT',s.mul(-.0086,d)))
    cold=s.anim('Fog',[(2,0),(66,0),(75,.1),(80,.11),(84,.065),(90,0),(114,.55),(130,1),(142,.6)])
    c=s.mix(c,s.mix((59,60,64),(28,56,83),cold),fog)
    if rev:
        c=s.mult(c,(.963,.804,.661))
        c=s.addv(c,s.scale((5,6,6),s.mul(s.gauss(w,1.201,.448),s.smooth(d,17.,5.))))
        c=s.mix(c,(37,49,61),s.mul(.45,s.smooth(d,12.,56.99)))
        back=s.anim('井口 • Cold spill',[(2,0.),(123.88,0.),(126.38,1.),(130.78,.993),(132,.69),(133.57,.274),(134.96,0.)])
        c=s.mix(c,s.mult(c,(.624,.859,1.067)),back)
        c=s.mix(c,(57,102,153),s.mul(.936,back,s.smooth(d,7.21,34.36)))
        c=s.mult(c,(.721,.81,.867))
        c=s.addv(c,s.scale((7,22,37),s.mul(field,.914)))
        rim=s.mul(s.gauss(w,.174,.272),s.pow(s.inv(s.facing()),2.63),s.smooth(d,18.,2.24))
        c=s.addv(c,s.scale((22,26,32),rim))
    else:
        from revival import obsidian
        c=obsidian(s,c,u,v,w,d,nz)
    return s.finish(c)
def ray_shader(rev=False):
    s=Shader('起重束 • Refracted prismatic rays')
    u,v,z=s.split(s.source('ShaderNodeTexCoord','Object'))
    theta=s.m('ARCTAN2',v,u)
    f=s.facing()
    t=s.anim('Flux',[(2,0),(164,tau*64)])
    s1=s.m('COSINE',s.add(s.mul(theta,4),s.mul(.24,t),s.mul(z,2)))
    s2=s.m('COSINE',s.add(s.mul(theta,7),s.mul(-.45,t),s.mul(z,3)))
    s3=s.m('COSINE',s.add(s.mul(theta,2),s.mul(.31,t),s.mul(z,4)))
    q=s.add(.023,s.mul(.73,s.pow(s.fac(s1,.5,1),4)),s.mul(.19,s.pow(s.fac(s2,.5,1),8)))
    rim=s.add(.014,s.mul(1.35,s.pow(s.inv(f),2.36)),s.mul(.023,s.pow(f,2.15)))
    inner=s.mul(q,s.pow(f,1.72))
    color=s.mix((75,163,255),(120,237,271),s.mul(.87,s.pow(s.fac(s3,.5,1),3)))
    edge=s.mul(.51,s.pow(s.fac(s2,.5,1),4),s.pow(s.inv(f),2))
    color=s.mix(color,(243,231,143),edge)
    length=s.add(.11,s.mul(.9,s.gauss(z,.668,.261)),s.mul(.31,s.gauss(z,.957,.061)))
    gain=s.mul(s.add(s.mul(rim,.925),s.mul(.38,inner)),s.inv(s.source('ShaderNodeNewGeometry','Backfacing')),length)
    if rev:
        sky=s.pow(s.fac(s.m('COSINE',s.add(s.mul(theta,2),s.mul(z,6.14),s.mul(.226,t))),.5,1),3.83)
        seam=s.pow(s.fac(s.m('COSINE',s.add(s.mul(theta,4),s.mul(z,-7.41),s.mul(-.147,t))),.5,1),9.1)
        dial=s.mul(s.gauss(z,.661,.252),s.add(.01,s.mul(.19,seam),s.mul(.156,sky)))
        rim=s.mul(s.pow(s.inv(f),2.019),s.add(.01,s.mul(.71,q),s.mul(.85,sky)))
        color=s.mix(color,(208,228,167),s.mul(.653,seam))
        gain=s.mul(s.add(s.mul(.146,gain),s.mul(s.add(rim,dial),length)),s.smooth(z,.413,.538),s.inv(s.source('ShaderNodeNewGeometry','Backfacing')))
    else:
        from revival import flux
        color,gain=flux(s,gain,color,t,theta,z,f,inner,q,u,v)
    return s.finish(color,gain,True)
def lens_shader(rev=False):
    s=Shader('天仪 • Charged lens')
    u,v,z=s.split(s.source('ShaderNodeTexCoord','Object'));f=s.facing()
    gold=s.smooth(z,1.395,1.484)
    c=s.mix((25,153,211),(205,220,114),gold)
    c=s.addv(c,s.scale((48,66,89),s.pow(s.inv(f),1.94)),s.scale((18,37,61),s.gauss(z,1.395,.065)))
    if rev:
        m=s.add(s.mul(.82,u),s.mul(.44,v),s.mul(1.24,s.sub(z,1.526)))
        amb=s.smooth(m,-.12,.155)
        t=s.anim('Lens flicker',[(2,0),(164,127)])
        fine=s.noise(s.xyz(s.mul(54,u),s.mul(43,v),s.add(s.mul(26,z),s.mul(.71,t))),4,2,.536,.617)
        c=s.mix((11,78,136),(128,196,218),s.add(.19,s.mul(.536,amb),s.mul(.138,fine)))
        c=s.mix(c,(269,251,129),s.mul(s.smooth(m,-.061,.061),s.smooth(z,1.431,1.548)))
        c=s.addv(c,s.scale((13,54,73),s.mul(s.gauss(z,1.549,.051),s.smooth(u,-.11,.17))))
        c=s.addv(c,s.scale((72,97,113),s.pow(s.inv(f),1.55)))
        c=s.addv(c,s.scale((5,75,126),s.mul(s.gauss(m,-.077,.041),s.smooth(z,1.38,1.45))))
        c=s.addv(c,s.scale((202,243,242),s.pow(s.smooth(fine,.61,.823),3.)))
        c=s.addv(c,s.scale((131,93,22),s.gauss(z,1.611,.012)))
    else:
        from revival import cornea
        c=cornea(s,c,u,v,z,f)
    return s.finish(c)
def inlay_shader():
    s=Shader('鎏银嵌字 • Shuttered luminous accents')
    c=s.pigment()
    t=s.smooth(s.dist(),8,52)
    return s.finish(s.scale(c,s.sub(.86,s.mul(.355,t))))
def build_freighter(c,m,red,rev=False):
    # Scale basis = one crate width. Chest center is the local origin.
    g=Geo(c,m['cargo'],'矿晶匣 • Vermilion' if red else '矿晶匣 • Obsidian')
    l=Geo(c,m['inlay'],'水银饰纹 • Inlaid silver')
    h=Geo(c,m['glow'],'辉光 • Aureoles')
    beam=Geo(c,m['lift'],'悬浮 • Tractive field')
    lens=Geo(c,m['lens'],'晶球 • Power cell')
    base=(61,22,24) if red else (27,23,29)
    c0=(49,21,24) if red else (15,16,22)
    top=(106,39,42) if red else (34,31,40)
    br=(118,54,36) if red else (48,38,33)
    iron=(27,31,38);polish=(86,74,59)
    bronze=(114,73,50) if red else (66,51,41)
    silver=(148,145,134)
    g.box((0,0,-.012),(.914,.914,.621),c0,.024,br)
    for v in (-1,1):
        g.tapered([(0,0,.25*v,.925,.925,.018),(0,0,.309*v,.997,.997,.017),
                   (0,0,.399*v,1,1,.016),(0,0,.419*v,.981,.981,.009)],top if v==1 else br)
        g.box((0,0,.405*v),(.999,.999,.019),bronze,.006,polish)
        g.box((0,0,.309*v),(1.009,1.009,.028),c0,.006,br)
        g.box((0,0,.419*v),(.91,.91,.013),base,.005,br)
        g.cyl((0,0,.429*v),.366,.011,c0,40)
        for r,w in [(.332,.016),(.302,.009),(.151,.013)]:
            g.ring((0,0,.438*v),r,w,.009,bronze,40)
    for j in range(4):
        a=j*pi*.5
        with g.at(a=a),l.at(a=a):
            g.box((0,-.463,.005),(.797,.022,.529),base,.011,bronze)
            g.box((0,-.476,.005),(.734,.014,.477),tint(base,.86))
            g.prism([(-.427,-.254),(-.163,-.254),(-.08,-.218),(.08,-.218),(.163,-.254),(.427,-.254),(.428,-.307),(-.427,-.307)],-.458,-.499,br,'Y')
            g.box((0,-.478,.356),(.931,.064,.128),top,.013,br)
            if rev:
                captive_front(g,l,red,iron,top,bronze)
                continue
            from revival import wear
            wear(g,l,red,base,br,top,iron,bronze)
            # Raised lozenge and central clasp
            for scale,off,hue in [(1,-.489,c0),(.906,-.50,br),(.732,-.506,tint(br,1.39))]:
                poly=[(-.125*scale,.276),(-.079*scale,.346),(0,.38),(.079*scale,.346),(.125*scale,.276),(.073*scale,.144),(.023*scale,.047),(-.023*scale,.047),(-.073*scale,.144)]
                g.prism(poly,off,off-.015,hue,'Y')
            l.geom([(0,-.541,.363),(.048,-.541,.302),(0,-.541,.219),(-.048,-.541,.302),(0,-.56,.302)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[(155,157,159),(97,105,114),(129,131,136),(186,185,170)],'faces')
            g.prism([(-.106,.178),(-.04,.054),(.04,.054),(.106,.178),(.131,-.222),(0,-.255),(-.131,-.222)],-.471,-.503,tint(c0,.7),'Y')
            for sig in (-1,1):
                with g.at(scale=(sig,1,1)),l.at(scale=(sig,1,1)):
                    g.prism([(.064,.061),(.125,.173),(.163,.118),(.163,-.258),(.102,-.267),(.101,-.023)],-.495,-.512,c0,'Y')
                    g.prism([(.222,.25),(.268,.218),(.356,.128),(.418,.128),(.419,.273),(.211,.273)],-.484,-.489,tint(br,.8),'Y')
                    g.box((.413,-.447,.005),(.096,.058,.536),tint(base,.9),.012,br)
                    # folded corner has a silvery hook over a dark engraved plate
                    g.prism([(.301,.051),(.336,.12),(.46,.12),(.464,-.064),(.34,-.064)],-.477,-.509,br,'Y')
                    l.prism([(.463,.092),(.338,.092),(.323,.075),(.348,.038),(.362,.079),(.463,.079)],-.512,-.515,silver,'Y')
                    l.prism([(.373,.024),(.40,-.004),(.455,-.004),(.44,-.022),(.391,-.022)],-.512,-.515,(152,160,166),'Y')
                    for poly,hue in [([(.135,-.134),(.126,.104),(.076,.061),(.079,.081),(.126,.138),(.143,.104),(.144,-.094)],(150,153,159)),
                                      ([(.137,-.147),(.151,-.223),(.124,-.252),(.122,-.183)],(173,174,167)),
                                      ([(.07,-.01),(.12,.027),(.106,-.018),(.087,-.021),(.087,-.172),(.07,-.191)],(147,147,151))]:
                        l.prism(poly,-.513,-.516,hue,'Y')
                    g.box((.44,-.492,.357),(.022,.041,.108),bronze,.004)
                    g.cyl((.374,-.512,.357),.013,.012,polish,8,axis='Y')
            g.beam((.39,-.409,.437),(.458,-.479,.437),.03,.012,bronze,.004)


    # Lift bell and an open cage reaching up to the core
    beam.cyl((0,0,.715),.331,.572,(122,204,253),44,.128)
    g.arc((0,0,1.014),[(.078,-.044),(.138,-.044),(.197,-.023),(.186,.011),(.177,.032),(.173,.091),(.11,.09),(.094,.035)],(28,34,41),36)
    g.ring((0,0,1.04),.163,.03,.045,(39,50,61),36)
    l.ring((0,0,.989),.185,.009,.006,(90,184,224),40)
    l.ring((0,0,1.051),.171,.013,.016,(150,205,222),40)
    for j in range(6):
        a=j*tau/6+.01
        g.arc((0,0,1.068),[(.163,-.016),(.18,-.016),(.183,.024),(.163,.018)],(32,37,45),6,a,a+.38)
        l.ring((0,0,1.068),.18,.005,.013,(223,209,121),5,a+.4,a+.79)
    # Pale blue ray vanes, tapered within the translucent cone
    for j in range(5):
        a=tau*j/5+.21
        with h.at(a=a):
            h.orb((.204,0,.701),.09,(25,65,105),10,7,(1,1,3.6))
    lens.orb((0,0,1.459),.162,(135,214,254),34,18)
    g.ring((0,0,1.464),.169,.034,.066,(29,35,48),42)
    g.ring((0,0,1.454),.185,.021,.046,(23,29,39),42)
    g.ring((0,0,1.489),.181,.009,.009,(88,95,100),42)
    g.arc((0,0,1.458),[(.086,.142),(.091,.16),(.077,.193),(.039,.207),(.019,.197),(.06,.143)],(48,54,61),36)
    l.ring((0,0,1.631),.081,.008,.006,(252,244,158),32)
    g.cyl((0,0,1.659),.048,.017,(37,45,46),20,.039)
    for j in range(4):
        with g.at(a=j*pi/2),l.at(a=j*pi/2):
            g.prism([(.176,1.442),(.206,1.443),(.215,1.472),(.199,1.504),(.167,1.511),(.149,1.465)],-.045,.045,(19,31,38),'Y')
            l.rod((0,-.075,1.636),(0,-.131,1.562),.0034,(246,241,164),.0027,6)
            l.rod((0,-.168,1.428),(0,-.136,1.363),.003,(129,228,255),.002,6)
    with g.at((0,0,1.46),pi/2,axis='X'),l.at((0,0,1.46),pi/2,axis='X'):
        g.ring((0,0,0),.173,.018,.037,(32,39,48),32,pi-.21,tau+.21)
        l.ring((0,0,0),.185,.004,.006,(178,221,250),32,pi+.2,tau-.2)
    # Faceted lower keystone and fine luminous mark in the open centre
    for j in range(2):
        with g.at(a=pi*j),l.at(a=pi*j):
            g.prism([(-.082,1.329),(-.063,1.359),(0,1.332),(.063,1.359),(.082,1.329),(.067,1.289),(0,1.268),(-.064,1.289)],-.128,-.075,iron,'Y')
            for k in [-1,1]:
                l.rod((k*.062,-.154,1.235),(0,-.159,1.212),.004,(202,211,126),.005,5)
            l.rod((0,-.16,1.205),(0,-.16,1.128),.011,(102,233,251),.002,6)
            with l.at((0,-.161,1.206),pi*.5,axis='X'):
                l.ring((0,0,0),.023,.007,.012,(84,202,250),16)
                l.ring((0,0,0),.047,.006,.012,(46,158,228),16,-.79,.78)
                l.ring((0,0,0),.047,.006,.012,(46,158,228),16,pi-.78,pi+.78)
    for k in (-1,1):
        with g.at(scale=(k,1,1)),l.at(scale=(k,1,1)),h.at(scale=(k,1,1)):
            g.prism([(.172,1.343),(.201,1.392),(.274,1.369),(.311,1.308),(.291,1.276),(.236,1.293),(.211,1.33)],-.098,.086,(36,39,47),'Y')
            g.tapered([(.221,0,1.308,.068,.155,.015),(.248,0,1.391,.129,.109,.018),(.236,0,1.413,.05,.097,.012)],(43,55,64))
            g.prism([(.2,1.325),(.222,1.35),(.29,1.321),(.291,1.27),(.25,1.269)],-.112,-.085,(20,23,34),'Y')
            l.cyl((.223,0,1.303),.036,.017,(142,205,242),12)
            l.rod((.244,0,1.401),(.286,0,1.447),.006,(145,183,143),.0002,5)
            h.orb((.216,0,1.239),.091,(63,167,224),12,8,(.65,.62,1.41))
            h.orb((.225,0,1.387),.104,(60,137,194),10,6)
    h.orb((0,0,1.436),.472,(39,103,152),22,11)
    h.orb((0,0,1.548),.323,(89,96,51),16,9)
    if rev:
        h.orb((.079,-.026,1.536),.197,(111,126,54),15,9)
        h.orb((.142,.049,1.528),.146,(142,104,47),12,8)
        h.orb((-.042,-.055,1.416),.308,(19,115,149),14,8)
    h.orb((0,0,1.207),.205,(25,91,138),16,9)
    h.orb((0,0,1.003),.287,(45,92,137),18,10,(1,1,.37))
    h.orb((0,0,.473),.522,(26,61,119),20,9,(1,1,.33))
    for sig in (-1,1):
        h.orb((sig*.23,-.093,.457),.171,(56,102,191),12,6,(1,1,.53))
    if rev:
        g.box((0,0,.423),(.498,.978,.033),(55,60,62),.007,(61,67,72))
        g.box((0,0,.443),(.421,.824,.025),(35,38,41),.009)
        g.cyl((0,0,.457),.156,.017,(47,50,55),32)
        g.ring((0,0,.463),.156,.015,.021,(63,64,53),28)
        g.ring((0,0,.468),.135,.01,.006,(26,25,23),32)
        for i in [-1,1]:
            with g.at(scale=(i,1,1)),l.at(scale=(i,1,1)):
                g.prism([(.012,1.599),(.074,1.565),(.092,1.571),(.082,1.612),(.027,1.634),(.006,1.638)],-.088,-.111,(57,58,47),'Y')
                l.rod((.006,-.111,1.638),(.076,-.106,1.622),.004,(291,274,147),.0015,6)
                g.cyl((.242,-.066,1.414),.029,.008,(49,48,42),12)
                g.box((.204,0,1.332),(.01,.046,.121),(15,32,41),.003)
                g.prism([(.174,1.345),(.231,1.371),(.292,1.362),(.293,1.319),(.228,1.327)],-.075,-.102,(52,61,73),'Y')
                l.rod((.238,-.069,1.341),(.266,-.051,1.255),.009,(72,182,235),.0005,6)
                for k in range(3):
                    l.rod((.287,-.003,1.351),(.344+k*.008,.004,1.376+k*.004),.005,(184,215,145),.0005,5)
        g.prism([(-.033,1.019),(-.063,1.137),(-.066,1.243),(.018,1.263),(.069,1.22),(.038,1.081),(.029,1.036)],-.063,-.144,(26,43,53),'Y')
        g.cyl((0,-.093,1.236),.037,.035,(30,47,56),12,.031)
        g.cyl((0,-.097,1.251),.022,.012,(53,61,71),12,.019)
        for j in range(3):
            with l.at(a=j*2.094):
                l.ring((0,0,1.004),.208,.006,.008,(104,227,255),14,-.331,.641)
                l.ring((0,0,1.01),.209,.0025,.004,(207,218,154),13,.641,1.211)
        for i in range(0,len(h.C),4):
            h.C[i]*=.73;h.C[i+1]*=.642;h.C[i+2]*=.643
    else:
        from revival import deck,crown
        # the strength of the separate glow elements is calibrated against the glass
        for i in range(0,len(h.C),4):
            w=.329 if h.C[i+2]>h.C[i+1] and h.C[i+1]<.28 else .77
            h.C[i]*=w;h.C[i+1]*=w;h.C[i+2]*=w
        deck(g,l,red)
        crown(g,l,h)
    g.finish();l.finish();beam.finish(True);lens.finish(True);h.finish(True)
class Freighters:
    def __init__(self,library,m,rev=False):
        self.m=m
        m.update(cargo=cargo_shader(rev),lift=ray_shader(rev),lens=lens_shader(rev),inlay=inlay_shader())
        self.groups=[]
        for i in range(2):
            c=coll('D%d │ '%(i+1)+['黑曜箱 • Obsidian','朱漆箱 • Carmine'][i],library)
            build_freighter(c,m,i,rev)
            self.groups.append(c)
    def add(self,col,name,p,size=1.,orient=0,red=False,bank=0,tilt=0,flight=None,span=None,bob=None,custom=None):
        obj=root_empty(col,name,p,orient)
        obj.instance_type='COLLECTION';obj.instance_collection=self.groups[int(red)]
        obj.empty_display_type='PLAIN_AXES';obj.empty_display_size=.032
        obj.scale=(size,)*3;obj.rotation_euler=(tilt,bank,orient)
        if flight is not None:
            for row in flight:
                key(obj,'location',row[0],row[1:4])
                if len(row)>4:key(obj,'rotation_euler',row[0],row[4:7])
        if bob:
            t0,t1,phase,amplitude=bob
            for t in np.arange(t0,t1+.4,.44):
                s=sin(phase+2.43*t)
                key(obj,'location',t,(p[0]+.24*amplitude*cos(t+phase),p[1],p[2]+s*amplitude))
                key(obj,'rotation_euler',t,(tilt+.02*sin(phase+1.7*t),bank+.02*s,orient+.053*cos(t*1.36+phase)))
        if span:show_for(obj,*span)
        if custom is not None:custom(obj)
        return obj


def captive_front(g,l,red,iron,top,bronze):
    # Stainless wraps, a double latch and the horizontal silver hook seen on the east side.
    cap=(55,60,63) if not red else (122,51,39)
    band=(48,51,54) if not red else (78,33,27)
    clasp=(16,14,14) if not red else (51,21,19)
    g.prism([(-.43,-.226),(-.478,.295),(.478,.295),(.43,-.226)],-.474,-.485,band,'Y')
    g.box((0,-.482,.003),(.893,.039,.114),(17,15,15),.006)
    g.cyl((0,-.489,.028),.273,.019,(15,19,24),16,axis='Y')
    g.cyl((0,-.5,.028),.233,.011,(11,15,19),18,axis='Y')
    g.prism([(-.46,-.218),(-.478,-.277),(-.311,-.295),(.443,-.274),(.436,-.195)],-.474,-.498,cap,'Y')
    for s1 in [-1,1]:
        with g.at(scale=(s1,1,1)),l.at(scale=(s1,1,1)):
            g.box((.371,-.506,.006),(.173,.014,.143),(25,20,19),.008)
            g.box((.408,-.52,-.011),(.097,.009,.089),(69,65,54),.008)
            g.beam((.17,-.516,.004),(.426,-.516,.004),.041,.084,(16,16,16))
            # The original silver bar has two broken, asymmetric ends.
            for pp in [[(.459,-.034),(.342,-.034),(.315,-.009),(.352,-.009),(.358,-.019),(.413,-.019),(.395,.011),(.43,.01),(.436,-.018),(.459,-.018)],
                       [(.461,.009),(.408,.009),(.382,-.019),(.367,.006),(.392,.033),(.428,.033),(.461,.036)],
                       [(.43,.057),(.328,.057),(.295,.016),(.321,.002),(.352,.038),(.405,.038)],
                       [(.18,.031),(.277,.031),(.266,.015),(.192,.015),(.182,.008)],
                       [(.204,-.028),(.234,.002),(.242,-.006),(.296,-.007),(.303,-.028)]]:
                l.prism(pp,-.534,-.538,(203,196,183),'Y')
            p=[(.008,.199),(.133,.215),(.169,.153),(.144,-.184),(.104,-.248),(.037,-.268),(.012,-.24)]
            g.prism(p,-.508,-.554,(34,30,27),'Y')
            g.prism(shrink(p,.038),-.554,-.559,bronze,'Y')
            g.prism(shrink(p,.085),-.558,-.562,clasp,'Y')
            g.prism([(.152,.211),(.168,.139),(.143,-.175),(.13,-.138),(.14,.143)],-.54,-.559,(17,13,11),'Y')
            g.box((.42,-.488,.328),(.154,.063,.146),top,.013,(51,51,50))
            g.prism([(.004,.194),(.061,.167),(.106,.253),(.151,.296),(.217,.352),(.04,.351)],-.55,-.568,tint(cap,.86),'Y')
    g.prism([(-.262,.408),(.248,.408),(.221,.332),(.097,.268),(.037,.193),(-.044,.197),(-.136,.297),(-.231,.329)],-.512,-.573,cap,'Y')
    g.prism([(-.179,.388),(.18,.391),(.144,.37),(.094,.312),(.018,.289),(-.085,.311)],-.568,-.576,tint(cap,.717),'Y')
    g.prism([(-.083,.33),(.088,.329),(.015,.212),(-.024,.212)],-.574,-.578,tint(cap,.91),'Y')
    g.box((0,-.501,-.293),(.352,.08,.044),bronze,.009)

