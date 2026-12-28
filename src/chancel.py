"""Stone diaphragm and light slots descending from the sundial to the first gallery."""
from core import *
def baffle():
    s=Shader('光井 • Slotted blue granite')
    p=s.pos();x,y,z=s.split(p);ax=s.abs(x)
    n=s.noise(s.mult(p,(.46,.49,1.68)),.246,3,.604,.1)
    dark=s.smooth(z,-13.,-59.)
    c=s.mix((113,145,175),(111,121,121),dark)
    vertical=s.mul(s.gauss(x,0,14.11),s.smooth(z,-191,-103))
    c=s.addv(c,s.scale((12,11,12),vertical))
    c=s.addv(c,s.scale((22,21,19),s.gauss(z,-138.,44.)))
    c=s.addv(s.scale(c,.87),s.scale(s.pigment(),.147))
    c=s.scale(c,s.add(.979,s.mul(.033,n)))
    c=s.mult(c,s.mix((1,1,1),(.752,.822,.878),s.smooth(ax,12.,32.)))
    return s.finish(c)
def baffle_frame(g,l):
    obs=(57,69,78);mid=(81,97,119);shade=(48,62,76);flat=(59,76,96);rim=(109,123,143)
    g.part('光井 • 上缘垂幕')
    l.part('光井 • 纵向透光棱')
    # The narrow white opening is housed inside a series of deeply recessed leaves.
    g.box((0,285.91,-114.19),(61.7,11.22,201.8),flat,.82,rim)
    for sd in (-1,1):
        with g.at(scale=(sd,1,1)),l.at(scale=(sd,1,1)):
            g.prism([(1.56,-13.44),(31.,-12.11),(32.11,-126.11),(18.,-149.61),(9.61,-131.41),(4.46,-87.34),(4.21,-53.14),(2.04,-48.79)],274.81,281.47,flat,'Y')
            g.box((15.62,276.11,-13.38),(28.61,8.17,1.4),mid,.314,rim)
            g.beam((1.431,276.139,-12.59),(30.74,276.14,-11.95),9.6,.714,rim,.18)
            g.beam((1.267,274.11,-13.41),(30.74,274.11,-12.69),1.6,.74,obs,.197)
            for j in range(4):
                g.box((4.11+j*6.24,275.21,-12.223),(5.96,7.37,.417),mid,.152)
            # Tall recessed side panels, their seams following the arch behind.
            g.panel([(5.73,-17.41),(16.21,-15.37),(15.7,-70.61),(12.,-79.71),(6.211,-74.41)],274.99,274.32,mid,'Y',.03,obs)
            g.beam((19.,274.7,-15.117),(18.31,274.7,-75.41),.718,.711,obs,.151)
            g.tapered([(1.35,273.87,-40.31,1.,5.,.24),(1.841,273.97,-34.64,1.63,4.47,.426),(1.731,274.5,-24.,1.42,6.747,.312),(1.71,274.7,-20.461,1.33,6.64,.271)],shade)
            g.prism([(.21,-14.47),(1.21,-14.16),(2.11,-17.42),(2.03,-18.98),(.31,-19.41)],270.61,276.,mid,'Y')
            l.box((1.741,270.58,-18.84),(1.88,1.34,.66),(183,202,215),.169)
            g.prism([(.47,-38.72),(1.69,-37.11),(1.81,-47.49),(.91,-51.91),(.21,-51.3)],271.47,276.1,obs,'Y')
            g.beam((3.51,273.17,-84.11),(6.717,276.,-119.61),1.33,1.561,shade,.33)
            g.box((4.,273.8,-117.73),(2.,6.31,68.74),obs,.63)
            g.box((3.44,271.44,-115.63),(.83,2.47,61.12),rim,.27)
            g.tapered([(3.63,271.73,-164.31,1.14,2.27,.32),(4.11,271.73,-146.11,1.61,3.11,.38),(4.17,273.,-120.,1.836,2.78,.351)],mid)
            g.box((19.,276.4,-148.41),(31.4,5.6,134.),shade,.741)
            for h in (-104.,-144.,-181.):
                g.prism([(4.,h+.622),(12.,h+2.74),(18.,h+2.7),(23.,h+6.3),(26.,h+6.3),(26.,h-5.44),(9.,h-3.67),(4.,h-2.91)],269.75,275.,obs,'Y')
                g.beam((5.72,269.94,h+.22),(17.61,269.94,h+2.14),1.141,1.31,mid,.24)
    # Only the small upper window has a silver border. The long lower slot steps out
    # from the surface to throw back the light, interrupted by a dark transverse course.
    g.box((0,275.36,-24.37),(4.16,5.371,29.63),shade,.51)
    l.box((0.,270.66,-14.5),(1.31,2.63,8.61),(213,226,235),.203)
    p=[(-1.39,-22.86),(-.32,-21.77),(.32,-21.77),(1.39,-22.86),(1.39,-34.64),(.68,-35.71),(-.68,-35.71),(-1.39,-34.64)]
    g.prism([(x*1.27,(z+29.)*1.061-29.) for x,z in p],270.3,274.,rim,'Y')
    l.prism(p,269.81,270.81,(181,207,220),'Y')
    l.prism([(-1.,-23.47),(.167,-22.61),(.75,-33.67),(-.381,-32.71)],269.73,270.,(210,229,233),'Y')
    l.box((0.,270.41,-37.216),(1.817,1.44,3.11),(211,224,229),.311)
    g.prism([(-1.81,-39.14),(-2.34,-52.31),(0.,-57.11),(2.34,-52.31),(1.81,-39.14)],271.71,276.11,obs,'Y')
    l.box((0.,270.34,-70.74),(1.918,2.13,16.47),(221,229,229),.248)
    l.prism([(-1.68,-85.21),(1.68,-85.21),(2.73,-88.61),(2.73,-103.37),(-2.73,-103.37),(-2.73,-88.61)],270.7,274.1,(249,254,254),'Y')
    l.box((0.,272.31,-130.69),(5.783,5.171,45.24),(256,263,260),.466)
    g.box((0.,270.04,-105.23),(13.841,7.667,4.73),mid,.354)
    g.box((0.,268.71,-106.67),(18.417,5.261,.734),shade,.271)
    l.box((0.,273.37,-166.391),(5.776,4.71,26.186),(168,176,174),.31)
    l.box((0.,273.37,-199.844),(5.776,4.71,21.96),(125,135,139),.369)
def return_steps(g,sd,i,y,z):
    g.part(('西' if sd<0 else '东')+('首桥' if i==0 else '次桥')+' • 弧拱倒角与阶台')
    with g.at((0,y,z),scale=(sd,1,1)):
        foot=14.633 if i==0 else 18.34
        slate=(71,76,84);stone=(94,102,113);light=(118,127,132);dark=(37,46,54)
        # The shoulder reaches the load-bearing ribs one bay ahead of the bridge.
        g.prism([(foot-.86,-1.),(foot+.31,1.03),(foot+2.14,1.72),(foot+2.14,3.31),(26.,3.31),(28.,1.6),(28.,-5.),(21.,-5.21),(17.,-3.71)],-.341,8.873,stone,'Y')
        g.box((foot+3.,4.35,2.14),(4.14,9.62,2.71),light,.326)
        g.box((23.16,4.31,3.027),(6.881,10.34,1.316),slate,.317)
        g.prism([(foot-.8,-.32),(foot+1.47,1.521),(foot+1.63,3.72),(foot+2.467,3.72),(foot+2.38,1.316),(foot+.61,-.49)],-1.,9.36,light,'Y')
        # Raised spring line and a separate projecting course under each half arch.
        a=np.linspace(.0,pi*.474,23)
        r=21.11 if i else 20.64
        h=18.16 if i else 16.37
        def xz(t,s):
            return (r*sin(t)+s*sin(t),-7.83-h*(1-cos(t))-s*cos(t))
        p=[xz(t,1.) for t in a]+[(22.12,-31.21),(26.8,-31.21),(26.8,-2.31),(4.1,-2.314),(.0,-5.93)]
        g.prism(p,-.24,9.21,slate,'Y')
        for t0,t1 in zip(a[:-1],a[1:]):
            p=[xz(t0+.003,-.3),xz(t1-.003,-.3),xz(t1-.003,1.17),xz(t0+.003,1.17)]
            g.prism(p,-.754,9.47,stone,'Y')
        g.box((22.41,3.91,-26.51),(5.,11.61,14.37),slate,.67)
        g.box((22.41,4.27,-22.11),(6.74,12.7,2.26),dark,.51)
        g.box((22.41,4.27,-25.61),(5.63,11.81,3.21),slate,.462)
        g.prism([(16.31,-9.37),(22.12,-15.11),(24.,-14.11),(24.,-6.),(19.67,-3.61)],-.818,8.74,slate,'Y')
def detail(col,m):
    g=Geo(col,baffle(),'中轴外壳 • Louvered light well')
    l=Geo(col,m['lit'],'井中之昼 • Continuous channel')
    baffle_frame(g,l)
    g.finish();l.finish()
    landing(col,m)
    a=Geo(col,m['bridge'],'桥端 • Steps and springers')
    for sd in (-1,1):
        for i,(y,z) in enumerate([(248.4,-69.5),(190.3,-106.9)]):return_steps(a,sd,i,y,z)
    a.finish()


def landing_light():
    s=Shader('星港下层 • Threshold of the inner court')
    p=s.pos();x,y,z=s.split(p);u=s.abs(x)
    nx,ny,nz=s.split(s.norm())
    color=s.pigment()
    cloud=s.noise(s.mult(p,(.5,.411,.723)),.46,3,.647,.161)
    val=s.add(.739,s.mul(.121,s.abs(nx)),s.mul(.165,s.m('MAXIMUM',0,nz)),s.mul(.076,cloud))
    color=s.scale(color,val)
    focus=s.mul(s.gauss(x,0.,23.),s.gauss(y,278.,31.),s.gauss(z,-10.,7.))
    color=s.mix(color,(197,214,227),s.mul(.376,s.smooth(y,214.,268.),s.smooth(u,39.,16.)))
    color=s.addv(color,s.scale((53.,52.,53.),focus))
    color=s.scale(color,s.sub(1,s.mul(.29,s.smooth(z,.0,11.71))))
    return s.finish(color)
def landing(col,m):
    # Flared plan of the lip and a vertical spindle with two square tenons.
    g=Geo(col,landing_light(),'上层水庭 • Landing and carved piers')
    l=Geo(col,m['lit'],'上层水庭 • Glass tenons')
    rim=(140,168,189);slate=(123,147,169);pale=(153,177,193);dark=(81,105,130);ink=(44,56,84)
    g.part('上层水庭 • 银灰铺装')
    def point(t,x,k):
        y=273.413+56.743*t+.0047*x*x*(1-t)
        z=-11.317+2.131*t+.00086*x*x
        return (x,y,z+k)
    for j in range(-7,7):
        left=j*4.43;right=left+4.43
        for i in range(5):
            t0=i*.2;t1=t0+.2
            # A recessed seam and two polished coping courses at the lip.
            rows=[]
            for x in np.linspace(left+.018,right-.018,5):
                rows.append([point(t,x,z) for t,z in [(t0,-3.68),(t0,-.21),(t0+.003,-.01),(t1-.003,.0),(t1,-.2),(t1,-3.69)]])
            g.loft(rows,tint(slate,1.+.023*((i+j)%3)))
        g.loft([[point(t,x,z) for t,z in [(0.,-1.37),(-.006,-.31),(.0,.21),(.017,.278),(.027,.113),(.033,-1.86)]] for x in np.linspace(left,right,6)],rim)
    for sd in (-1,1):
        with g.at(scale=(sd,1,1)),l.at(scale=(sd,1,1)):
            name='西' if sd<0 else '东'
            g.part(name+'庭 • 护栏塔')
            l.part(name+'庭 • 角灯')
            for i in range(5):
                y=280.+i*10.
                g.prism([(18.41,y+2.),(19.,y+2.56),(20.,y-.16),(22.31,y+.47),(22.,y+3.61),(19.714,y+3.63)],-10.61,-9.54+.376*i,pale)
                g.beam((22.11,y,-10.+i*.317),(25.5,y+4.71,-10.33+i*.317),1.441,1.417,dark,.191)
            # Each cheek sits on a real pedestal which runs to the lower cornice.
            for x,y,h,w,c in [(28.433,234.74,7.34,5.211,ink),(28.21,315.43,20.141,8.87,dark),(16.66,339.84,11.261,4.11,rim)]:
                with g.at((x,y,h)),l.at((x,y,h)):
                    g.tapered([(.0,.0,-32.74,w*1.96,w*2.4,1.23),(.0,.0,-16.311,w*1.694,w*2.07,1.274),(.0,.0,-8.37,w*1.21,w*1.853,.93),(.0,.0,-4.617,w*.937,w*1.41,.763),(.0,.0,-1.344,w*.887,w*1.211,.691),(.0,.0,.11,w*.55,w*.914,.399)],c)
                    g.box((0.,.0,-3.41),(w*1.063,w*1.41,.577),c,.122,dark)
                    g.prism([(-.27*w,-5.681),(-.1*w,-1.123),(.1*w,-1.123),(.268*w,-5.681)],-.744*w,-.613*w,c,'Y')
                    g.prism([(-.73,-1.31),(-.47,2.011),(0.,3.14),(.419,1.981),(.74,-2.77)],-1.467,1.386,c,'Y')
                    g.beam((-.131*w,-.761*w,-4.211),(-.24*w,-.846*w,-8.11),.67,.94,c,.17)
                    g.beam((.131*w,-.761*w,-4.211),(.24*w,-.846*w,-8.11),.67,.94,c,.17)
                    if y>270.:
                        l.box((0.,-.752*w,-3.74),(.267,.431,1.37),(143,177,198),.113)
            g.prism([(25.2,233.1),(30.614,232.33),(35.,247.47),(29.1,305.8),(24.731,313.91),(23.433,280.19)],-19.226,-10.64,ink)
            g.beam((27.,235.43,2.17),(27.93,251.,-8.47),3.73,3.26,ink,.813)
            g.prism([(26.,301.),(27.733,293.4),(29.161,305.6),(31.3,322.),(25.,325.),(22.11,323.1),(18.72,334.77),(14.39,333.),(19.936,318.3)],-12.23,4.37,slate)
    g.part('上层水庭 • 锁柱')
    g.tapered([(0,276.,-21.31,2.66,5.75,.43),(0.,274.37,-11.71,2.9,4.37,.62),(0.,274.11,-10.61,2.734,3.91,.63),(0.,274.,-6.161,2.21,3.146,.361),(.0,274.,-5.43,1.747,1.941,.26)],slate)
    l.box((.0,272.23,-9.14),(.81,2.,6.44),(219,234,237),.17)
    l.box((.0,294.2,-10.07),(.54,40.67,.814),(204,220,225),.14)
    # Convex paving under the thin centreline which continues toward the gate.
    g.loft([[point(t,x,z) for x,z in [(-1.633,-2.1),(-1.34,.101),(-.631,.23),(.72,.253),(1.23,.13),(1.676,-2.71)]] for t in np.linspace(.0,1.,26)],rim)
    g.finish();l.finish()

