"""The central apse, mechanical sundial and socket details of the axial walls."""
from core import *
from atmosphere import glow_geo
C=(0.,447.,0.)
def dial():
    s=Shader('日晷 • Silvered opal')
    co=s.pos();x,y,z=s.split(co)
    r=s.v('LENGTH',s.xyz(x,s.sub(y,447.),0))
    n=s.noise(s.mult(co,(.447,.712,.161)),.441,3,.58,.133)
    c=s.pigment();nx,ny,nz=s.split(s.norm())
    c=s.scale(c,s.add(.838,s.mul(.111,s.abs(nz)),s.mul(.094,n)))
    k=s.ramp(r,69.,6.97)
    c=s.addv(c,s.scale((72.,71.,63.),k))
    c=s.mix(c,(239,240,239),s.mul(s.ramp(r,66.,3.),.438))
    c=s.addv(c,s.scale((34.,35.,34.),s.ramp(r,67.,42.)))
    return s.finish(c)
def sundial(g,l):
    pale=(161,182,191);blue=(102,134,157);steel=(107,125,139);shell=(155,163,166);slate=(75,100,122)
    g.part('银盘 • 星芒与同心槽')
    # Radial rosette raised from the light well. The light column rises through a real open throat.
    profile=[(8.21,-16.6),(8.24,-10.46),(8.66,-9.21),(9.81,-8.62),(10.27,-8.62),(11.83,-8.92),(13.57,-11.36),(16.71,-12.18),(17.02,-11.48),(17.44,-11.2),(18.23,-11.25),(19.31,-12.91),(23.4,-13.89),(24.33,-14.58),(24.31,-16.12)]
    g.arc(C,profile,pale,112)
    rings=[(8.22,.655,-9.71,.69,blue),(9.73,.631,-8.316,.86,(187,207,214)),(11.68,.82,-9.236,1.12,steel),(16.2,.77,-11.57,.61,blue),(18.23,.86,-11.51,1.294,slate),(23.58,.81,-13.88,1.44,(138,158,174)),(25.67,1.17,-15.1,3.27,pale),(28.43,1.71,-15.67,3.83,slate),(32.68,.611,-11.716,.71,steel),(34.1,.723,-11.29,.89,pale),(37.42,.576,-11.61,.83,blue),(43.89,1.05,-14.13,.783,slate),(45.81,.815,-13.98,1.11,pale),(53.98,.69,-13.29,1.74,steel)]
    for r,w,z,h,c in rings:g.ring((0.,447.,z),r,w,h,c,116)
    for r,w,z,h in [(7.13,2.03,-11.79,.57),(11.05,.811,-9.16,.73),(25.51,.377,-13.37,.448),(31.28,.67,-11.6,.71),(51.76,1.1,-15.14,1.591)]:
        l.ring((0.,447.,z),r,w,h,(218,229,231),111)
    l.cyl((0.,447.,-14.411),8.314,1.323,(253,268,278),80)
    g.part('银盘 • 花瓣形滑靴')
    for j in range(16):
        a=tau*j/16;b=a+tau/16
        g.arc(C,[(28.68,-17.61),(29.92,-13.43),(31.,-11.76),(33.7,-11.44),(34.53,-12.16),(37.4,-12.46),(40.,-17.63)],shell,8,a+.008,b-.008)
        g.arc(C,[(39.87,-18.41),(40.63,-16.33),(42.81,-15.58),(44.1,-14.27),(46.91,-14.94),(49.1,-15.72),(50.31,-18.88)],blue if j%2 else steel,8,a+.018,b-.018)
        with g.at(C,a),l.at(C,a):
            # The point, rib and inner tongue sit at three related heights.
            g.prism([(11.,0),(13.94,-1.21),(21.06,-2.91),(25.51,-1.771),(28.32,0),(25.51,1.77),(21.06,2.91),(13.94,1.21)],-15.433,-12.46,blue)
            g.tapered([(19.5,0,-12.53,13.71,2.619,1.12),(18.8,0,-11.9,11.31,1.83,.774),(17.2,0,-10.87,5.39,.61,.281)],pale)
            g.box((23.68,.0,-12.022),(1.131,2.661,.901),steel,.171)
            g.prism([(21.47,.0),(25.41,-.31),(27.54,.0),(25.41,.312)],-13.47,-12.09,pale)
            g.beam((29.14,.0,-13.74),(32.67,.0,-10.673),1.67,1.251,slate,.244)
            g.box((35.,0,-11.113),(6.29,2.147,1.41),steel,.411,pale)
            g.box((34.87,.0,-10.377),(3.8,.591,.248),blue,.062)
            for k in range(-2,3):
                with g.at(a=.071*k):
                    g.box((40.,.0,-15.44),(3.8 if not k else 2.41,.41,2.26),pale)
            if j%2==0:
                g.prism([(39.,-1.93),(45.,-3.61),(52.11,-1.59),(54.631,0),(52.11,1.59),(45.,3.61),(39.,1.93)],-17.,-13.64,steel)
                l.box((48.,0,-13.221),(5.622,.67,.958),(201,215,223),.211)
    g.part('银盘 • 角片与抵座')
    for i in range(6):
        a=i*tau/6+tau/12.
        if i==4:continue
        with g.at(C,a),l.at(C,a):
            g.tapered([(60.,0,-19.,19.,17.41,2.88),(59.,0,-12.34,15.82,14.49,2.67),(57.1,.0,-4.33,12.66,10.78,2.11),(57.,0,1.12,8.17,7.97,1.3),(57.314,0,3.93,6.543,5.991,.931)],slate)
            g.tapered([(57.82,0,2.311,7.36,6.77,1.),(57.81,0,3.93,6.87,6.11,.78),(57.22,0,4.31,5.37,4.481,.647)],blue)
            g.box((57.81,0,4.31),(3.77,2.17,.441),pale,.11)
            for sd in (-1,1):
                g.prism([(48.,-16.3),(54.,-2.11),(57.63,2.88),(58.41,3.14),(62.36,-8.27),(68.,-13.47),(77.64,-15.23),(76.1,-19.32),(52.71,-19.2)],sd*3.14,sd*4.93,steel,'Y')
                g.beam((48.7,sd*3.95,-15.853),(54.61,sd*3.95,-2.81),.727,.525,pale,.157)
            g.box((51.27,0,-6.771),(2.92,6.12,3.37),blue,.417,pale)
            for k in range(3):
                l.box((49.673,-1.5+1.5*k,-6.87),(.521,.513,1.967),(206,220,228),.147)
        # A curved backplate clamps the full width of each return at the heel.
        g.arc(C,[(63.81,-11.1),(66.7,-13.71),(71.17,-14.211),(74.,-16.21),(73.23,-19.01),(63.61,-18.67)],blue,7,a-.137,a+.137)
    g.part('银盘 • 内侧列柱')
    for i in range(24):
        a=i*tau/24
        with g.at(C,a),l.at(C,a):
            g.tapered([(74.,0,-21.,14.36,7.12,1.134),(81.,0,-16.31,17.5,6.11,1.1),(88.03,0,-13.11,8.77,4.31,.773)],steel)
            g.beam((83.83,0,-14.47),(93.41,0,-7.423),3.67,2.01,slate,.314,blue)
            g.beam((89.67,.0,-8.43),(93.38,.0,-6.21),.622,.743,pale,.142)
            for j in (-1,1):
                g.beam((72.32,2.33*j,-16.91),(84.91,2.51*j,-13.55),.617,1.333,blue,.17)
            if i%3==2:
                g.box((101.,0,-4.43),(9.17,6.83,1.044),blue,.417,pale)

def axial_core(col,m):
    g=Geo(col,dial(),'银斗 • Channels and steps')
    l=Geo(col,m['lit'],'银盘 • Glass threads')
    sundial(g,l)
    g.finish();l.finish()
    diagrid(col,m)


def west_cast():
    s=Shader('星港下层 • Apron in half light')
    pos=s.pos();x,y,z=s.split(pos);u=s.abs(x)
    nx,ny,nz=s.split(s.norm())
    metal=s.pigment()
    high=s.m('MAXIMUM',nz,0.)
    N=s.add(.771,s.mul(.076,s.abs(nx)),s.mul(.117,s.abs(ny)),s.mul(.147,high))
    pat=s.noise(s.mult(pos,(.931,.84,1.73)),.561,4,.72,.231)
    pat2=s.noise(s.mult(pos,(.13,.271,.31)),.439,4,.62,.433)
    c=s.scale(metal,s.mul(N,s.add(.937,s.mul(.067,pat),s.mul(.064,pat2))))
    r=s.v('LENGTH',s.xyz(x,s.sub(y,447.),0.))
    warmed=s.mul(s.gauss(r,221.,24.),s.smooth(u,83.,163.),s.gauss(z,-17.,21.))
    c=s.addv(c,s.scale((31,18,12),warmed))
    dusk=s.mul(s.smooth(u,60,138),s.smooth(y,155,360))
    c=s.mix(c,(69,74,81),s.mul(dusk,.39))
    fire=s.mul(s.gauss(z,-24,18),s.gauss(u,124.,52.),s.gauss(y,196,39.))
    c=s.addv(c,s.scale((14,7,4),fire))
    j=s.mul(s.smooth(z,-17.,13.),s.gauss(u,64.,34.),s.smooth(y,171.,265.))
    c=s.addv(c,s.scale((5,13,21),j))
    sheen=s.mul(s.gauss(z,10.,6.),high,s.gauss(u,131.,42.),s.gauss(y,258.,98.))
    c=s.addv(c,s.scale((18,30,48),sheen))
    wing=s.mul(s.gauss(u,57.,27.),s.gauss(y,221.,96.),s.gauss(z,3.,27.))
    c=s.addv(c,s.scale((4.,13.,19.),wing))
    return s.finish(c)
def saddle(g,l,sd,h):
    label=('西' if sd<0 else '东')+'翼'
    g.part(label+' • 翼墙趾座')
    l.part(label+' • 下层暖窗')
    ink=(14,20,26);black=(14,18,25);mid=(22,34,45);blue=(29,52,74);flint=(24,35,43);char=(23,24,29);bright=(37,69,98)
    # Extend an enclosing plinth well into the floor and terminate on a flared octagonal course.
    g.prism([(31.,143.),(37.,137.),(50.,137.),(63.,141.),(77.67,155.),(80.,177.),(75.,201.),(64.,215.),(32.,224.)],-49.,-27.,ink)
    g.tapered([(56.1,176.8,-38.21,46.71,65.,7.61),(55.83,177.36,-23.73,43.16,60.52,6.71),(55.49,182.71,-18.61,42.62,55.,5.47),(55.39,194.74,-14.44,37.1,59.81,4.18),(54.1,207.,-1.51,32.,41.61,4.121),(52.6,227.,4.311,24.,23.67,3.71)],mid)
    # The dark return on the far edge turns toward the light, two cheek panels and a keyed rib.
    for j in range(2):
        with g.at((.0,11.62*j,-5.66*j-4.86)):
            rows=[(40.2,150.,-20.24,20.11,12.),(40.17,153.,-16.48,22.6,16.),(41.01,163.,-12.81,25.,18.56),(41.1,174.,-8.21,26.91,21.),(40.61,187.,-3.671,29.71,24.),(39.66,203.,1.21,31.62,26.),(39.3,220.,7.59,32.76,31.8),(38.6,238.,12.62,30.23,38.71),(38.31,247.,15.66,26.411,39.48),(37.61,258.,18.92,23.13,39.21)]
            sec=[(.0,.579),(.0,.231),(.108,.061),(.273,.0),(.61,.076),(.81,.147),(1.027,.36),(1.103,.76),(1.023,1.),(.11,1.)]
            g.loft([[(x+w*u,y,z-k*h) for u,k in sec] for x,y,z,w,h in rows],
                   [c for i in range(len(rows)-1) for c in [mid,blue,blue,mid,flint,ink,mid,ink,black,ink]]+[ink,mid],mode='faces')
            for u,k,col in [(.05,.122,mid),(.21,.027,blue),(.63,.071,ink)]:
                def camber(x,y,z,w,h):return [(x+w*u+dx,y,z-h*k+dz) for dx,dz in [(-.94,-1.24),(-.67,.24),(.22,.78),(1.,.26),(1.1,-1.611)]]
                g.loft([camber(*row) for row in rows],col)
    g.part(label+' • 扶壁端座与壁龛')
    # Window has slots separated by a pair of diagonal bracing bars in front of the lamp chamber.
    with g.at((66.41,161.21,-15.11)),l.at((66.41,161.21,-15.11)):
        g.tapered([(0,0,-27.61,23.19,32.03,2.42),(.0,.0,-16.37,22.74,31.42,2.06),(0,0,-6.45,20.47,21.31,2.77),(0,0,3.64,18.93,13.22,2.63),(-1.36,4.31,6.441,14.76,10.4,1.63)],flint)
        g.box((.36,-8.1,-.296),(15.1,6.,12.),mid,1.11,blue)
        g.prism([(-5.9,5.71),(5.9,5.71),(6.9,4.31),(6.9,-4.311),(6.,-5.31),(-6.,-5.31),(-6.9,-4.31),(-6.9,4.31)],-12.17,-10.4,ink,'Y')
        g.box((.0,-12.47,.311),(12.4,1.31,10.057),char,.417)
        for j in range(4):
            h0=3.712-2.251*j
            for side in (-1,1):
                with l.at(scale=(side,1,1)),g.at(scale=(side,1,1)):
                    l.prism([(.441,h0+.46),(5.48,h0+.72),(5.48,h0-.63),(1.1,h0-.1)],-13.477,-12.74,(107,64,39),'Y')
                    g.box((5.94,-13.123,h0),(.811,1.967,2.216),black,.183)
                    if not j%3:
                        l.box((.184,-13.41,h0),(.388,.34,.72),(137,79,50),.077)
        for side in (-1,1):
            g.prism([(side*5.67,4.67),(side*9.38,4.87),(side*10.87,-10.74),(side*9.01,-13.61),(side*6.84,-13.48),(side*5.41,-9.81)],-13.24,-6.4,mid,'Y')
            g.beam((side*6.217,-12.89,-.78),(side*9.4,-15.04,-9.4),1.626,2.44,ink,.38)
        g.box((0,-12.86,-9.491),(10.81,3.7,4.721),char,.551)
        l.box((0,-14.897,-9.464),(6.684,.54,1.733),(151,92,50),.168)
        g.box((0,-15.22,-11.44),(8.116,6.228,.827),flint,.182)
        g.tapered([(-1.,-2.11,4.,15.11,13.5,1.81),(-1.71,1.71,7.83,13.74,12.53,1.13),(-4.71,7.1,10.59,8.17,10.25,.84)],mid)
        g.prism([(-9.47,4.04),(-4.64,7.89),(-2.,8.43),(2.46,6.48),(4.467,4.04)],-12.,-7.,ink,'Y')
        h.append(((sd*66.46,141.24,-25.12),8.4,(71,31,14),(1.31,1.66,.751)))
    # A raised crest on the visible flank; double hairline along the joint.
    g.part(label+' • 胸甲与云纹')
    # Long broken dark leaf set in a bevelled blue plate that follows the ogive.
    rows=[(45.7,151.,-15.733,18.,5.34),(45.22,156.,-12.81,24.83,6.412),(44.36,163.,-9.34,28.96,7.76),(43.91,171.,-6.61,28.273,7.27),(43.58,182.,-3.44,26.711,7.721),(43.1,195.,.731,23.14,6.77),(42.06,205.,4.457,21.74,6.64),(41.93,219.,9.34,20.331,7.61),(41.64,232.,12.71,17.611,7.241),(41.66,240.,15.81,13.711,8.41),(41.17,250.,18.741,8.561,7.3)]
    outer=[(-.143,1.21),(-.053,.111),(.182,-.011),(.61,.006),(.891,.364),(1.01,.711),(.92,1.342),(.34,1.37)]
    g.loft([[(x+w*u,y,z-d*k) for u,k in outer] for x,y,z,w,d in rows],[c for i in range(len(rows)-1) for c in [ink,mid,blue,mid,mid,ink,ink,black]]+[ink,mid],mode='faces')
    for start,end,shift,b,col in [(1,7,.396,1.721,ink),(1,6,.491,.47,bright),(4,10,.351,1.44,ink),(4,9,.267,.446,mid)]:
        rr=[]
        for j in range(start,end+1):
            x,y,z,w,h=rows[j];t=(j-start)/(end-start)
            r=(.21+.981*sin(t*pi)**.531)*b
            u=shift+.173*sin(t*pi*1.11)-.231*t
            rr.append([(x+w*u+dx*r,y,z+dz*r+1.11) for dx,dz in [(-1.17,-1.471),(-1.03,.016),(-.511,.416),(.33,.289),(.966,-.44),(1.1,-1.67)]])
        g.loft(rr,col)
    g.beam((46.42,156.12,-11.61),(43.17,182.61,-3.71),1.69,1.06,blue,.29)
    g.prism([(32.71,142.),(41.04,142.),(52.71,148.),(44.51,161.),(39.72,193.),(32.72,201.)],-39.1,-19.47,ink)
    g.box((36.1,167.44,-16.75),(7.6,53.41,7.631),mid,1.77)


def sweep(g,l,sd,h):
    # The stepped outer plaza bends into the two honeycomb lamp housings along r = 230.
    label=('西' if sd<0 else '东')+'弧'
    mid=(29,37,47);lo=(19,27,39);dark=(21,25,32);rim=(38,56,79);top=(34,53,78);cool=(39,66,92)
    g.part(label+' • 斜面飘檐')
    l.part(label+' • 坡道灯带')
    sources=[(194.66,331.03,-4.21),(172.01,294.42,-6.671),(142.39,263.91,-8.312),(105.91,241.22,-9.41)]
    # Coordinates are defined as radius and angle about the centre of the bastion.
    a0=-1.351;a1=-.318
    def roof(a):
        j=(a-a0)/(a1-a0)
        return 7.41+7.39*j+.74*sin(j*4.71)
    def r0(a):
        # The inner rib rises above the wall on the far end.
        z=roof(a)
        return [(172.,-41.3),(174.,z-2.36),(181.11,z+.36),(185.61,z+1.1),(193.91,z),(196.6,z-1.71),(206.1,z-5.71),
                (213.1,z-10.441),(222.,z-16.4),(232.,z-24.81),(234.21,z-27.38),(235.44,-20.14),(235.44,-38.61),(219.,-43.61)]
    def radial(rows,angles):
        return [[(r*cos(a),447.+r*sin(a),z) for r,z in rows(a)] for a in angles]
    # A stepped shell of bevelled panels. Front edges are separate recessed courses.
    for j in range(12):
        a=lerp(a0,a1,j/12);b=lerp(a0,a1,(j+1)/12)
        phis=np.linspace(a+.00045,b-.00046,6)
        tone=tint(mid,1.+.053*(j%3))
        cross=radial(r0,phis)
        g.loft(cross,[c for i in range(5) for c in [lo,top,rim,cool,tone,tone,mid,mid,tone,dark,lo,dark,dark,dark]]+[dark,tone],mode='faces')
        g.loft(radial(lambda a:[(177.7,roof(a)-1.4),(179.86,roof(a)+1.12),(187.52,roof(a)+1.56),(191.68,roof(a)+.94),(192.67,roof(a)-.721),(188.,roof(a)-3.1)],phis),top)
        g.loft(radial(lambda a:[(231.6,roof(a)-23.87),(234.87,roof(a)-26.52),(237.71,roof(a)-29.93),(238.99,roof(a)-32.7),(238.81,-31.41),(236.2,-33.51),(234.66,-28.74)],phis),mid)
        if j in (1,3,5,9,11):
            g.loft(radial(lambda a:[(178.44,roof(a)-.377),(179.86,roof(a)+1.461),(188.4,roof(a)+1.88),(188.71,roof(a)+1.21),(179.12,roof(a)-.57)],phis[1:5]),(70,107,139))
        with g.at(C,a):
            g.beam((191.99,0,roof(a)-.527),(212.817,0,roof(a)-10.14),1.38,1.043,lo,.14)
            g.beam((212.77,0,roof(a)-10.21),(232.44,0,roof(a)-24.98),1.61,1.31,lo,.17)
            if j%3==2:
                g.tapered([(182.6,0,roof(a)-4.31,14.13,9.31,1.31),(181.7,.0,roof(a)+2.27,12.14,8.7,1.26),(180.6,0,roof(a)+4.18,9.74,6.48,1.1),(180.41,0,roof(a)+4.53,8.77,6.31,1.21)],mid)
                g.box((182.,0,roof(a)+4.56),(3.16,3.17,.71),top,.227)
    g.part(label+' • 楔形肋板与散热片')
    for j,(x,y,z) in enumerate(sources):
        a=atan2(y-447.,x);r=hypot(x,y-447.)
        with g.at(C,a),l.at(C,a):
            # Stone fins flare out into the projection at the end of each ridge.
            z0=roof(a)
            pp=[(173,z0-4.41),(174,z0+1.79),(179,z0+4.83),(187.6,z0+4.17),(194.1,z0+1.676),(201,z0+.263),(210,z0-3.88),(216,z0-5.96),(224,z-1.47),(r+.49,z-.34),(r+1.11,z-3.361),(r-7,z-6.473),(207,z0-17.),(180,z0-9.1)]
            g.prism(pp,-5.67,5.67,lo,'Y')
            g.beam((181.31,0,z0+4.421),(194.,.0,z0+1.58),5.89,1.89,top,.313)
            g.beam((194.,.0,z0+1.76),(201.,.0,z0+.52),5.413,1.813,mid,.29)
            g.beam((201.,.0,z0+.47),(216.,.0,z0-6.22),5.416,1.61,mid,.23)
            g.beam((216.,.0,z0-6.22),(r,.0,z-.034),5.41,1.67,mid,.23)
            # The lip of each beacon is angled toward the floor.
            g.box((r+.71,.0,z-.02),(3.476,6.617,3.336),dark,.473,mid)
            g.box((r+2.256,.0,z+.947),(1.9,7.14,1.17),lo,.41)
            l.box((r+3.11,0,z-.248),(.861,5.087,1.73),[(176,108,59),(194,128,71),(197,137,77),(201,143,88)][j],.148)
            for k in range(2):
                sg=-1 if k==0 else 1
                g.box((r+2.41,sg*2.723,z-.518),(.711,.613,2.061),mid,.157)
                g.beam((r-5.,sg*4.411,z-6.64),(r+2.53,sg*4.16,z-1.1),1.524,1.334,lo,.244)
                if j in (0,1):
                    g.beam((r+1.41,sg*5.41,z-4.77),(r+11.1,sg*5.29,z-15.84),2.67,2.51,dark,.421)
                    g.beam((r+11.1,sg*5.29,z-15.84),(r+24.3,sg*5.291,z-24.18),2.24,2.87,lo,.322)
            for k in range(2):
                count=7-k*2
                for n in range(count):
                    aa=-(.047+.00617*n)
                    with g.at(a=aa),l.at(a=aa):
                        rr=213.+8.7*k;zz=z0-10.1-6.127*k
                        g.beam((rr,0,zz+.33),(rr+2.6,0,zz-1.481),.859,.712,(42,33,35))
                        l.beam((rr,.04,zz+.37),(rr+2.4,.04,zz-1.247),.427,.624,(83,56,48) if j<3 else (111,69,44))
        h.append(((x*sd,y-3.611,z-.87),11.41,(63,33,14),(1.,1.,.77)))
    # Bent, overhanging skirt projected over the inner shoulder of the two amber wells.
    g.part(label+' • 悬臂阳台')
    paths=[(172.,222.,-29.3,12.,6.7),(183.,233.,-28.14,11.2,6.6),(194.,245.,-27.6,10.4,6.),(204.2,258.,-26.39,10.,5.9),(211.21,272.,-25.2,9.67,5.5),(216.2,286.,-23.47,9.43,5.46),(219.43,299.,-21.73,9.411,5.32),(221.54,313.,-19.73,9.77,5.13),(222.93,327.,-17.63,9.77,4.93),(223.11,341.,-15.46,10.61,5.12),(221.81,358.,-12.63,10.71,5.1),(218.91,376.,-9.71,10.81,5.2),(215.42,396.,-7.91,11.12,5.3)]
    rows=[[(x+u*w,y,z-v*d) for u,v in [(-.51,.227),(-.411,-.017),(.318,-.117),(.525,.086),(.491,.764),(.331,.976),(-.44,.814)]] for x,y,z,w,d in paths]
    g.loft(rows,[(20,25,29) if n else (32,39,43) for i in range(len(rows)-1) for n in [1,0,0,1,1,1,1]]+[mid,lo],mode='faces')
    g.path([v[2] for v in rows],.431,(56,49,40),6)
    for i in range(1,len(rows),2):
        x,y,z,w,d=paths[i];g.beam((x-w*.5+1.21,y,z-.5*d),(x-29.11,y-4.41,z-1.611*d),4.41,4.7,mid,.36)
    with g.at((221.64,310.47,-18.71),.41),l.at((221.64,310.47,-18.71),.41):
        g.cyl((.0,-3.31,-1.66),3.14,5.22,lo,12,axis='Y')
        g.cyl((.0,-6.,-1.66),2.98,.44,mid,12,axis='Y')
        l.cyl((.0,-6.337,-1.66),2.446,.36,(112,185,208),12,axis='Y')
        l.cyl((.0,-6.521,-1.66),1.6,.345,(158,225,237),12,axis='Y')
    h.append(((sd*222.,304.,-20.),6.41,(58,108,136),(1.21,1.31,.941)))

def diagrid(col,m):
    g=Geo(col,west_cast(),'外冠 • Western stairs')
    l=Geo(col,m['lit'],'阶梯灯 • Raking lights')
    h=[]
    for sd in (-1,1):
        with g.at(scale=(sd,1,1)),l.at(scale=(sd,1,1)):
            saddle(g,l,sd,h)
            sweep(g,l,sd,h)
    g.finish();l.finish()
    glow_geo(col,m['glow'],'外冠 • Pools of amber',h)

