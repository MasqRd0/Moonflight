from core import *
from atmosphere import glow_geo,aura_shader
def phase_lamp(name,alarm=False):
    s=Shader(name)
    u,v,w=s.split(s.source('ShaderNodeTexCoord','Object'))
    f=s.facing()
    # The conical mantle is ribbed by a set of fine glass flutes.
    theta=s.m('ARCTAN2',u,v)
    f1=s.pow(s.fac(s.m('COSINE',s.mul(theta,9)),.5,1),107)
    f2=s.pow(s.fac(s.m('COSINE',s.mul(theta,37)),.5,1),21)
    stripes=s.add(.86,s.mul(f1,.73),s.mul(f2,.087))
    edge=s.add(.16,s.mul(.58,s.pow(f,.75)),s.mul(.46,s.pow(s.ramp(f,.23,.018),3)))
    tail=s.pow(s.sat(s.inv(w)),1.77)
    gate=s.inv(s.source('ShaderNodeNewGeometry','Backfacing'))
    color=s.pigment()
    if alarm:
        val=s.anim('First alarm',[(2,0),(43.57,0),(43.79,1),(44.76,1),(45.3,.86),(48,0)])
        color=s.mix(color,(247,140,99),val)
    return s.finish(color,s.mul(gate,stripes,edge,tail,1.19),True)
def scanner(col,m,mat,n,p,direction,radius,length,scan=None,fixture=True,brightness=1.):
    g=Geo(col,mat,'光锥  '+n,p)
    g.cyl((0,0,.5),.006,1,tint((154,219,255),brightness),80,1.)
    lamp=g.finish(True);lamp.scale=(radius,radius,length)
    lamp.rotation_mode='QUATERNION'
    lamp.rotation_quaternion=Vector(direction).to_track_quat('Z','Y')
    if scan:
        for t,d,k in scan:
            key(lamp,'rotation_quaternion',t,Vector(d).to_track_quat('Z','Y'))
            key(lamp,'scale',t,(radius*k,radius*k,length*k))
    if fixture:
        G=Geo(col,m['well'],'探灯支架  '+n,p)
        G.orb((0,0,.29),.68,(61,50,45),12,8)
        G.cyl((0,0,.87),.68,.46,(48,32,28),10,.5)
        G.ring((0,0,.37),.69,.2,.15,(99,58,36),20)
        G.finish()
        l=Geo(col,m['lit'],'信号灯  '+n,p)
        l.orb((0,0,.32),.2,(242,142,68),7,4)
        l.ring((0,0,.52),.687,.056,.094,(216,101,58),12)
        l.finish()
    return lamp
def lamps_a(col,m):
    mat=phase_lamp('蓝光 • Sweep / alert',True);m['beam']=phase_lamp('蓝光 • Searchlight')
    for side in [-1,1]:
        # Pivoting search lights at the parapet
        near=(-40.411,-5.47,5.713) if side<0 else (37.83,-.594,3.52)
        close=[(2,(-side*.9,-.24,-1),.73),(8,(-side*.61,-.3,-1),.71),(13,(-side*.35,-.18,-1),.75),
               (24,(-side*.74,-.2,-1),.68),(32,(-side*.83,-.14,-1),.78),(36,(-side*.63,-.24,-1),.75),
               (39,(-side*.44,-.3,-1),.72),(42,(-side*.71 if side<0 else -.54,-.09,-1),.89),
               (43.36,(-side*.68,-.12,-1),.96),(43.97,(-side*.73,-.21,-.311),.61),
               (44.68,(-side*.57,.27,-1),.25),(44.96,(-side*.36,.5,-1),.011)]
        scanner(col,m,mat,'A'+str(side),near,(0,0,-1),5.01,25.7,scan=close,fixture=False,brightness=1.09)
        for i in range(2):
            x=(side*22.713 if i==0 else side*20.679)
            y=(16.189 if i==0 else 31.89)
            z=(-84.797 if side<0 else -91.45)-56.17*i
            d=(-side*.56,.02,-1)
            seq=[(2,d,.717),(33,(-side*.62,-.151,-1),.77),(39,(-side*.47,-.15,-1),.831),(42,(-side*.434,-.14,-1),.923),(44,(-side*.47,-.16,-1),.78),(44.78,(-side*.38,-.23,-1),.147),(45.25,(-side*.38,-.1,-1),.001)]
            scanner(col,m,mat,'B%d.%d'%(i,side),(x,y,z),d,3.276,32.2,seq,False,1.021)
        scanner(col,m,m['beam'],'C'+str(side),(side*133.91,95.4,5.4),(-side*.61,-.28,-.67),7.81,46,[(2,(-side*.54,.07,-.73),1),(15,(-side*.75,-.29,-.65),1),(24,(-side*.45,-.4,-.65),1),(35,(-side*.89,-.09,-.714),1),(45,(-side*.884,.116,-.81),1)],False,.927)
    almost=[((-16.26,181,-168.33),(.19,-.37,-.87),20.43,3.67),((-11.14,173,-211.72),(.47,-.568,-.81),23.94,3.93),
            ((16.7,160.39,-182.1),(-.88,-.307,-.797),22.11,3.59),((-19.31,153.,-162.31),(.647,-.28,-.837),23.7,3.48),
            ((7.823,180.,-183.91),(-.68,-.35,-.81),20.18,3.01)]
    for i,(point,dr,L,rr) in enumerate(almost):
        change=dr[0]+.36*(-1 if i%2 else 1)
        anim=[(2,(change,*dr[1:]),.14),(26,(change,*dr[1:]),.47),(39.,dr,.831),(42.361,(change,*dr[1:]),1.),(44.1,dr,.818),(47.2,(change,*dr[1:]),.91),(48.396,dr,.89),(49.42,dr,.001)]
        ob=scanner(col,m,m['beam'],'前哨 '+str(i),point,dr,rr,L,anim,False,.911)
        show_for(ob,2,49.47)
def dust(col,m,name,pnts,kind='add',mat=None):
    g=Geo(col,m[kind] if mat is None else mat,name)
    for x,y,z,r,c in pnts:
        g.geom([(x-r,y,z),(x+r,y,z),(x,y-r,z),(x,y+r,z),(x,y,z+r),(x,y,z-r)],[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)],c)
    return g.finish()
def motes(col,m,name,clusters,seed=9,interval=(2,62),drift=(2,4,7),count=35,scale=1.,brightness=1.,size=1.):
    R=random.Random(seed)
    for index in range(3):
        pts=[];haze=[]
        for i,p in enumerate(clusters):
            a=R.uniform(-2,2);b=R.uniform(-2,2)
            for j in range(count//3):
                t=R.gauss(0,1)*scale;u=R.gauss(0,1)*scale
                x=p[0]+3*t*a+u;y=p[1]+u*3+t*4*b;z=p[2]+t*7+u
                c=tint(R.choice([(65,134,256),(89,229,250),(247,235,134),(168,246,217)]),R.uniform(.25,1.46)*brightness)
                r=size*R.uniform(.02,.24)*R.uniform(.26,1)
                pts.append((x,y,z,r,c))
                if j==2:haze.append(((x,y,z),r*18,tint(c,.23),(1,1,1)))
        grp=root_empty(col,name+' • Dust %02d'%index)
        ob=dust(col,m,name+' • Specks',pts);ob.parent=grp
        if haze:
            h=Geo(col,m['glow'],name+' • Scintillation')
            for p,rr,cc,sc in haze:h.orb(p,rr,cc,9,5,sc)
            h.finish(True).parent=grp
        for t in np.linspace(interval[0],interval[1],10):
            a=t*.81+index*1.77
            key(grp,'location',float(t),(drift[0]*sin(a*.68),drift[1]*cos(a*.53),drift[2]*sin(a*.41)))
def starfields(col,m):
    r=random.Random(492)
    pts=[]
    for _ in range(1180):
        side=r.choice([-1,1])
        x=side*r.uniform(33,328);y=r.uniform(15,309);z=r.uniform(-35,2)
        c=tint(r.choice([(194,201,209),(226,201,138),(211,247,241),(201,237,244)]),r.random()*.94+.24)
        pts.append((x,y,z,r.uniform(.06,.47)*r.uniform(.24,1.27),c))
    ob=dust(col,m,'轨道浮尘  •  Frost',pts)
    for t in range(1,63,3):key(ob,'location',t,(sin(t*.4)*.67,cos(t*.23)*1.85,sin(t*.47)*1.4))
    motes(col,m,'氤氲星云',[(-42,-156,142),(-69,-35,101),(6,-192,119),(109,-40,118),(20,-130,140),(-82,-91,158),(28,-226,94),(-33,-96,43),(83,-16,18),(-40,-132,74),(10,-17,56),(-76,-77,54)],213,(2,50),(14,8,15),44,1.68,.95,.83)
    motes(col,m,'井畔幽光',[(-36,-22,-75),(-43,-12,-165),(63,-27,-104),(31,-21,-79),(4,32,-40),(-18,44,-146),(17,54,-118),(7,88,-119),(-18,74,-101),(-15,86,-165),(17,119,-203),(-12,119,-218),(-6,38,-198)],784,(28,64),(3,7,7),36,.87,.92,.68)
def falling_stars(col,m):
    r=random.Random(7742)
    pal=[(77,165,240),(89,171,236),(108,234,211),(154,215,250),(208,210,104),(100,135,255),(171,219,211)]
    for i in range(10):
        # A train of thin tapered prisms with real depth, moving toward the city
        g=Geo(col,m['add'],'流光  •  Tempered star %02d'%i);p=Geo(col,m['glow'],'微晕  •  Tails %02d'%i)
        v=Vector((r.uniform(-9,9),r.uniform(59,77),r.uniform(-31,-23)))
        for j in range(22):
            t=r.uniform(1.5,39.5)
            py=lerp(-322,-147,clamp(((t-2)/36)**1.6 if t>2 else 0))
            z=lerp(148,67,(t-2)/36)
            distance=r.uniform(14,99)
            co=Vector((r.uniform(-.98,.98)*distance,py+distance,z+r.uniform(-.21,.38)*distance))
            q=co-t*v
            c=tint(r.choice(pal),r.uniform(.55,1.2))
            length=r.uniform(3.8,12.5)
            width=r.uniform(.009,.039)
            with g.at(q,mat=v.to_track_quat('Z','Y').to_matrix()),p.at(q,mat=v.to_track_quat('Z','Y').to_matrix()):
                g.cyl((0,0,0),.001,length,c,5,width)
                g.cyl((0,0,length*.58),width,length*.16,tint(c,1.16),5,.004)
                p.orb((0,0,length*.17),1,tint(c,.28),7,4,(width*7,width*7,length*.81))
        for o in (g.finish(),p.finish(True)):
            key(o,'location',1,v);key(o,'location',43,v*43)
            show_for(o,2,43);linear(o)
    # The more prominent turquoise and azure streaks timed to the original pass
    rows=np.loadtxt(SRC/'path_a.csv',delimiter=',')
    for index,(t,u,v,reach,hue,slant) in enumerate([(2.009,.294,.96,1.08,(124,229,209),-.71),(8.65,.06,.4,2.9,(131,245,228),1.2),(11.01,.054,.326,2.96,(85,191,255),1.41),(15.45,.4,.18,2.6,(130,191,255),.16),(21.50,.411,.36,3.85,(120,255,230),.36),(24.03,.254,.815,.65,(119,206,182),.92),(28.2,.82,.264,1.1,(89,152,250),-.79),(31,.386,.15,1.4,(236,246,137),.68)]):
        r0=rows[np.argmin(abs(rows[:,0]-t))]
        q=aim(*r0[4:7]);C=Vector(r0[1:4])
        axis=Vector((slant,-1.,0.)).normalized()
        vect=q@Vector((axis.x*22,axis.y*22,-24))
        point=C+q@Vector(((u-.5)*1536/r0[7],(.5-v)*864/r0[7],-1))*8
        g=Geo(col,m['add'],'流星  •  Hero streak %d'%index)
        h=Geo(col,m['glow'],'流星  •  Aura %d'%index)
        w=reach*(.027 if index in (2,4) else .019)
        g.cyl((0,0,0),.002,reach,hue,8,w)
        g.cyl((0,0,reach*.62),w,reach*.24,tint(hue,1.55),8,.002)
        h.orb((0,0,.19*reach),1,tint(hue,.4),12,7,(w*6,w*6,reach*.94))
        for ob in (g.finish(),h.finish(True)):
            ob.rotation_mode='QUATERNION';ob.rotation_quaternion=vect.to_track_quat('Z','Y')
            for dt in [-.49,.57]:key(ob,'location',t+dt,point+vect*dt)
            show_for(ob,t-.48,t+.56);linear(ob)
def rim(col,m):
    # Golden launch sill, below the lens for the first second
    s=Shader('雾金 • Astral horizon glass')
    x,y,z=s.split(s.pos());c=s.mix((105,126,115),(138,168,146),s.ramp(y,-313,-282))
    d=s.noise(s.mult(s.pos(),(.35,1,1)),.45,3)
    c=s.addv(c,s.scale((72,50,9),s.smooth(d,.578,.702)))
    g=Geo(col,s.finish(c),'初始平台 • Glass cap')
    g.box((0,-327,124.15),(137,90,.46),(255,255,255));g.finish()
    l=Geo(col,m['lit'],'初始平台 • Rim')
    l.box((0,-282.1,124.61),(138,.60,.22),(243,234,98))
    l.box((0,-282.1,124.22),(139,.95,.29),(211,201,76));l.finish()
    haze=glow_geo(col,m['glow'],'初始平台 • Haze',[((0,-282,124.34),4.69,(83,89,54),(27,1.5,1.27))])
    for ob in list(col.objects):
        for t,z in [(2,-.771),(2+1/6,-.994),(2+2/6,-1.127),(2.5,-1.169),(2+4/6,-1.205),(2+5/6,-1.198),(3.,-1.214),(3+1/6,-1.338),(3+2/6,-1.807),(3.5667,-2.731),(3.899,-4.81)]:
            key(ob,'location',t,(0,0,z))
        show_for(ob,2,3.931)
    for t,k in [(2,1.),(2.33,.941),(2.78,.824),(3,.724),(3.195,.651),(3.432,.156),(3.743,0.)]:
        key(haze,'color',t,(1.,1.,1.,k))
def build_effects(parent,m):
    lamps_a(coll('03.1  警戒探照灯',parent),m)
    starfields(coll('03.2  辉尘',parent),m)
    falling_stars(coll('03.3  流星与碎屑',parent),m)
    rim(coll('03.4  起点',parent),m)
    close_particles(coll('03.5  掠光与火星',parent),m)


def close_particles(col,m):
    pat=np.loadtxt(SRC/'path_a.csv',delimiter=',')
    def pose(t):
        row=np.array([np.interp(t,pat[:,0],x) for x in pat.T]);return Vector(row[1:4]),aim(*row[4:7]),row[7]
    # Curved streams of bioluminescent motes. Each cluster stays in 3D as the camera passes.
    r=random.Random(6196)
    pal=[(56,91,246),(44,202,217),(76,159,236),(225,231,145),(188,244,175)]
    for idx,(t,u,v,dep,du,dv,bow,mult) in enumerate([(7.6,.37,.23,53,-.19,.24,.11,.94),(12,.75,.12,44,.14,-.35,.1,.58),
        (18,.58,.41,39,-.13,.28,.016,.63),(23.9,.595,.265,41,-.47,-.31,.086,1.02),(30.9,.83,.38,42,.12,-.32,.072,.93),
        (34.4,.66,.23,48,-.21,-.18,-.11,.79),(38.4,.87,.72,25,-.28,-.11,.023,.52),(40.7,.632,.39,35,.04,-.24,.032,.67),
        (44.7,.745,.717,41,.066,.33,-.041,.66),(46.7,.296,.650,48,.094,-.215,.033,.78),
        (49.33,.231,.77,29,.146,-.17,-.058,.9),(50.63,.29,.9,27,-.25,.11,.029,.8),
        (51.46,.6,.49,19,-.07,.21,.035,.63),(53.55,.65,.398,27,.087,.27,-.02,1),
        (54.93,.15,.86,21,.143,-.31,.03,.92),(55.7,.579,.23,27,.024,-.36,.03,.83),
        (57.49,.338,.7,38,-.06,.23,.04,.98),(59.52,.655,.441,32,.015,-.239,.03,.89)]):
        cen,q,f=pose(t)
        g=Geo(col,m['add'],'彗星尘 • '+str(idx));h=Geo(col,m['glow'],'星尘微光 • '+str(idx))
        n=97 if t<40 else 52
        for i in range(n):
            k=r.random();x=u+du*k+r.gauss(0,.009);y=v+dv*k+bow*sin(k*pi)+r.gauss(0,.011)
            d=dep*(1-k*.35+r.gauss(0,.047))
            p=cen+q@Vector(((x-.5)*1536/f,(.5-y)*864/f,-1))*d
            rr=(.20+1.47*r.random()**3)*d/f
            c=tint(r.choice(pal),r.uniform(.28,1.25)*mult)
            g.orb(p,rr,c,6,3)
            if i%2==1:h.orb(p,rr*11,tint(c,.28),8,5)
        vel=q@Vector((r.uniform(-2,2),r.uniform(-2,2),r.uniform(-5,-4)))
        for ob in [g.finish(),h.finish(True)]:
            # Object alpha drives the emission envelope of each passing cluster
            before=1.92 if t<35 else 1.14
            for dt,k in [(-before,.001),(-.28,.98),(0,1),(.47,1),(.79,.001)]:
                key(ob,'location',t+dt,vel*dt)
                key(ob,'color',t+dt,(1,1,1,k))
            show_for(ob,t-before,t+.81)
    # Tower sentry sparks, at exact passes of the two near lamps.
    for sgn,p in [(-1,(-40.38,-5.49,5.74)),(1,(37.81,-.63,3.52))]:
        g=Geo(col,m['lit'],'探灯警戒灯',p)
        g.orb((0,0,0),.36,(290,109,76),10,5)
        h=Geo(col,m['glow'],'警戒灯炫光',p)
        h.orb((0,0,0),2.1,(133,63,32),20,10)
        h.orb((0,0,0),1.31,(127,56,31),20,10,(1.61,.85,.28))
        for ob in [g.finish(),h.finish(True)]:
            for t,k in [(43.3,.005),(43.72,.89),(44.25,.47),(45,1),(45.58,.27),(45.86,.001)]:
                key(ob,'scale',t,(k,k,k))
            show_for(ob,43.30,45.87)
    # A cluster of amber lances passes up the left side
    for i in range(17):
        t=52.0+r.uniform(-.05,.05)
        cen,q,f=pose(t);d=r.uniform(15,21)
        x=r.uniform(-.06,.49);y=.852+.14*sin(x*6.2)+r.uniform(-.035,.078)
        off=Vector(((x-.5)*1536/f,(.5-y)*864/f,-1))*d
        p=cen+q@off
        trail=q@Vector((r.uniform(-.8,.15),r.uniform(-1,-.36),.25))
        g=Geo(col,m['add'],'火雨 • Counterfire')
        h=Geo(col,m['glow'],'金雨 • Sparks')
        g.rod((0,0,0),trail,.062,(434,336,217),.014,7)
        h.orb((0,0,0),1.04,(117,77,40),12,8)
        for ob in [g.finish(),h.finish(True)]:
            for dt,k in [(-.31,.01),(-.075,.96),(0,1),(.21,.28),(.34,.001)]:
                key(ob,'location',t+dt,p+trail*dt*34)
                key(ob,'scale',t+dt,(k,k,k))
            show_for(ob,t-.31,t+.35);linear(ob)
    # Amber anti-aircraft tracers peel past the edges of the lens.
    for idx,(t,u,v,dx,dy,curve,sz,c) in enumerate([
        (49.94,.89,.164,.34,-.08,0,.22,(117,230,155)),(51,.553,.862,.092,.38,.024,.96,(255,224,155)),
        (51.54,.66,.99,.17,.51,.026,.85,(255,173,87)),(51.91,.065,.71,-.25,.29,0,.22,(125,205,211)),
        (52.06,.93,.554,.23,.13,0,.36,(236,163,79)),(52.46,.74,.952,.33,.145,-.127,.92,(295,166,79)),
        (53.47,.154,.178,-.39,-.04,.012,1.08,(88,177,295)),(53.96,.054,.483,-.16,-.066,-.082,.68,(255,191,99)),
        (54.15,.87,.54,.24,-.05,0,.22,(213,104,60)),(54.45,.936,.748,.13,-.092,.102,.75,(265,204,86)),
        (54.95,.786,.69,.102,.182,.012,.29,(210,234,112)),(55.37,.125,.732,-.108,.26,0,.26,(234,190,100)),
        (57.7,.886,.624,.236,-.13,-.02,.35,(86,191,217))]):
        cen,q,f=pose(t)
        dep=r.uniform(12,23);w=.0114*dep*sz
        p=cen+q@Vector(((u-.5)*1536/f,(.5-v)*864/f,-1))*dep
        g=Geo(col,m['add'],'金焰 • Kinetic sparks %02d'%idx)
        h=Geo(col,m['glow'],'焰尾微光 • Flash %02d'%idx)
        tail=[]
        for j in range(13):
            a=j/12
            tail.append(q@Vector((dx*a*1536/f,-(dy*a+sin(pi*a)*curve)*864/f,-a*.35))*dep)
        g.orb((0,0,0),w*.72,tint(c,1.62),10,6)
        h.orb((0,0,0),w*7,tint(c,.35),12,7)
        for j,(p1,p2) in enumerate(zip(tail,tail[1:])):
            k=(12-j)/12
            g.rod(p1,p2,w*.68*k,tint(c,.54+1.25*k),w*.68*(k-1/12+.001),8)
            if j%2==0:h.orb(p1,w*(2.7+k*4),tint(c,.32*k),10,5)
        direction=q@Vector((dx*3.6,-dy*2.87,-1.1))*dep
        for ob in [g.finish(),h.finish(True)]:
            for dt,k in [(-.33,.001),(-.12,.53),(0,1),(.21,.62),(.42,.001)]:
                key(ob,'scale',t+dt,(k,k,k))
                key(ob,'location',t+dt,p-direction*dt)
            show_for(ob,t-.33,t+.43);linear(ob)

