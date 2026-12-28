from core import *
from atmosphere import glow_geo,mineral,directional
from effects import scanner,motes
ORIGIN=(0,190.48,-212)
def loc(p):
    x,y,z=p
    return (-y,ORIGIN[1]+x,ORIGIN[2]+z)
def geometry(col,m,name):
    return Geo(col,m,name,ORIGIN,pi/2)
def vestibule_shader():
    s=Shader('泊船厅 • Bronze and basalt')
    wp=s.pos();xx,yy,zz=s.split(wp)
    x=s.sub(yy,190.48);y=s.mul(xx,-1);z=s.add(zz,212);ax=s.abs(x);d=s.dist()
    basenoise=s.noise(wp,.87,5,.49,.21)
    tint=directional(s,mineral(s,s.pigment(),1.38,1.36),.38,.09,.55)
    grain=s.noise(s.mult(wp,(1.,.59,1.66)),3.19,3,.66,.1)
    patina=s.add(.82,s.mul(.26,basenoise),s.mul(.24,s.sub(grain,.5)))
    # pools of warm reflected light wash the two pilasters and fade out toward the exit
    aperture=s.mul(s.gauss(y,32,9.5),s.gauss(x,0,7),s.gauss(z,5.7,12))
    f=s.mul(s.gauss(y,30.9,9.72),s.gauss(z,.52,3.32),s.gauss(x,0,5.5))
    fl=s.mul(s.gauss(y,33.5,4.8),s.gauss(z,10.3,5.1),s.gauss(ax,3.91,2.1))
    fl2=s.mul(s.gauss(y,31.5,2.5),s.gauss(z,9.12,3.39),s.gauss(ax,4,1.13))
    falloff=s.mul(s.gauss(y,39,8),s.gauss(z,10.44,6.51),s.gauss(ax,4,3))
    c=s.addv(tint,s.scale((39,17,6),aperture),s.scale((77,43,22),f),s.scale((50,28,15),fl),
          s.scale((45,27,15),fl2),s.scale((23,13,9),falloff))
    c=s.scale(c,patina)
    dark=s.smooth(y,29.7,27.1)
    # cooler shade on the outer stems
    c=s.mix(c,s.scale(tint,.61),s.mul(.74,dark))
    c=s.scale(c,s.add(.735,s.mul(.24,s.smooth(y,29,33))))
    c=s.addv(c,s.scale((3,5,7),s.smooth(y,32,28)))
    grazelight=s.mul(s.gauss(z,8.82,2.71),s.gauss(y,36,5.66),s.gauss(ax,4.1,.88))
    relief=s.noise(s.mult(wp,(.79,.41,.55)),2.83,5,.64,.36)
    c=s.addv(c,s.scale((43,24,15),s.mul(grazelight,s.sub(s.mul(4,relief),1.65))))
    p=s.smooth(y,27.2,25.8)
    c=s.mix(c,s.addv(s.scale(tint,.67),(4,1,2)),s.mul(p,.63))
    fog=s.inv(s.m('EXPONENT',s.mul(d,-.011)))
    airy=s.anim('Passage illumination',[(2,0),(58,0),(62,.22),(65,.28),(67,.1),(69,.024),(70,.016),(73,.21),(75,.47),(80,.05)])
    c=s.mix(c,(63,64,64),s.mul(fog,.81))
    c=s.addv(c,s.scale((51,44,33),s.mul(fog,airy)))
    # A low pool of amber light across the first three flagstones. The upper castings only receive grazing light.
    nx,ny,nz=s.split(s.norm())
    slab=s.mul(s.smooth(nz,.51,.973),s.smooth(z,.49,.081),s.smooth(z,-.9,-.15),s.gauss(x,0,4.686))
    apron=s.mul(s.smooth(ax,10.3,4.82),s.gauss(y,29.57,6.532),s.gauss(z,.43,1.473))
    line=s.mul(s.gauss(x,-4.058,.673),s.gauss(z,8.337,1.904),s.gauss(y,30.021,1.335))
    stain=s.noise(s.mult(wp,(1.243,.917,.527)),3.156,5,.611,.351)
    warm=s.add(.731,s.mul(.426,stain))
    c=s.addv(c,s.scale((46,27,12),s.mul(slab,apron)),s.scale((28,15,4),apron),s.scale((71,39,12),s.mul(warm,line)))
    near=s.mul(s.gauss(y,36.717,8.019),s.gauss(z,8.677,7.0001),s.gauss(ax,4.2,.77))
    c=s.mult(c,s.mix((1,1,1),(1.077,.923,.762),s.mul(.936,near)))
    c=s.addv(c,s.scale((15,7,3),s.mul(near,warm)))
    c=s.mix(c,(58,53,49),s.mul(s.smooth(y,25.7,30.1),s.smooth(d,18.,56.),s.smooth(z,1.,-3.),.573))
    c=s.mix(c,(56,51,48),s.mul(.439,s.smooth(y,30.,22.),s.smooth(d,5.,35.)))
    threshold=s.anim('Landing · aperture',[(2,.7),(64,.53),(66,.604),(68.79,.784),(69.98,.837),(70.81,.918),(71.6,.951),(72.51,.753),(73.3,.722),(74.17,.831),(75.894,.696),(79.,.611),(86.,.816)])
    c=s.mult(c,s.mix((1,1,1),(.71,.643,.718),s.mul(s.gauss(y,32.721,15.),s.gauss(z,3.33,8.37),s.smooth(x,-1.71,2.02),.669)))
    c=s.scale(c,s.lerp(threshold,1,s.smooth(z,.56,-5.417)))
    c=s.addv(c,s.scale((49,26,6),s.mul(line,s.smooth(d,22.,7))),s.scale((6.11,5.831,6.641),s.smooth(y,27.2,25.88)))
    c=s.addv(c,s.scale((11,7,6),s.mul(s.smooth(nz,.27,.63),s.gauss(y,27.11,2.96),s.gauss(z,0,1.13))))
    end=s.smooth(y,41.,50.)
    c=s.mult(c,s.mix((1,1,1),(.879,.852,.79),s.mul(end,s.smooth(z,12.,1.))))
    return s.finish(c)
REVEAL=[(2,0),(84.3,0),(84.76,.18),(85,1.21),(85.167,3.21),(85.33,5.13),(85.5,6.17),(85.667,6.34),(85.9,6.53)]
def shaft_shader():
    s=Shader('巨门 • Dusk in the cargo shaft')
    wp=s.pos();xx,yy,zz=s.split(wp);x=s.sub(yy,190.48);y=s.mul(xx,-1);z=s.add(zz,212);ax=s.abs(x);d=s.dist()
    c=directional(s,mineral(s,s.pigment(),1.42,.65),.51,.073,.53)
    # Soft spill from the opening & raking shine on engraved pilasters
    warm=s.mul(s.gauss(ax,3,8.1),s.gauss(y,175,13),s.gauss(z,-34,16))
    ambient=s.mul(s.gauss(y,159,32),s.gauss(z,-42,13))
    light=s.anim('Luminance • Gate',[(2,1),(74,.41),(77,.82),(79,1),(80,.91),(81,.74),(82,.51),(83,.36),(84,.12),(85.45,.03)])
    c=s.addv(c,s.scale((55,25,17),s.mul(warm,light)),s.scale((18,8,4),s.mul(ambient,light)))
    c=s.scale(c,s.lerp(.69,1,s.smooth(d,19,86)))
    fog=s.sub(1,s.m('EXPONENT',s.mul(d,-.0096)))
    air=s.anim('Diving',[(2,1),(73,1),(75,.96),(78,.73),(79,.53),(80,.31),(82,.21),(84,.13),(84.9,.41)])
    fog=s.mul(fog,air)
    c=s.mix(c,(77,76,81),fog)
    k=s.mul(s.smooth(z,-21,-79),s.smooth(y,70,146))
    c=s.mix(c,(129,126,126),s.mul(.72,k,s.smooth(d,33,112)))
    saturation=s.mul(s.smooth(y,64,135),s.smooth(z,-63,-103))
    c=s.mix(c,(104,103,103),s.mul(.79,saturation))
    # Soft accumulation in the gorge, pale and shadowless immediately past the vestibule
    q=s.anim('Threshold mist',[(2,0),(70,.17),(72,.48),(74,.68),(75,.57),(76,.26),(77,.06),(78,0)])
    c=s.mix(c,(90,89,90),s.mul(q,s.smooth(d,19,92)))
    c=s.scale(c,s.sub(1,s.mul(.14,s.smooth(d,22,9))))
    # Project the bright aperture back onto the actual jambs, with a soft fringe at grazing angles.
    xxdir,yydir,zzdir=s.split(s.eye())
    station=s.add(187.30646,s.anim('Door depth',REVEAL))
    edge=s.sub(s.abs(s.add(x,s.mul(s.div(yydir,xxdir),s.sub(y,station)))),2.)
    edge=s.m('MAXIMUM',edge,0)
    fall=s.add(s.mul(.79,s.gauss(edge,.0,.61)),s.mul(.21,s.gauss(edge,0,1.43)))
    haze=s.anim('Pearl fringe',[(2,0),(77,0),(79,.18),(82,.39),(84,.51),(85,.623),(85.24,.91),(85.47,.53),(85.72,.035),(85.87,0)])
    c=s.mix(c,(233,240,242),s.mul(haze,s.smooth(y,161,183),s.smooth(z,-7,-14),s.smooth(z,-66,-60),fall))
    # Backscattered light from the slit. No imprinted plate on the structure.
    early=s.anim('Early veil',[(2,0),(63,.743),(68,.682),(70,.732),(72,.782),(73.93,.794),(74.8,.718),(75.741,.53),(77.1,.167),(78,.023),(79,0)])
    air=s.mul(early,s.smooth(d,15.816,92.23),s.smooth(y,70.3,108.4))
    c=s.mix(c,(83,79,77),air)
    baffle=s.mul(s.gauss(y,146.,49.),s.smooth(d,32.,94.),s.gauss(z,-32.,63.))
    c=s.mix(c,(64,65,66),s.mul(baffle,.418))
    bay=s.mul(s.gauss(y,124,47),s.gauss(z,-22.,32),s.smooth(d,69,22))
    c=s.mult(c,s.mix((1,1,1),(.812,.782,.75),s.mul(.851,bay)))
    # The thin highlight follows chips on the raised laurel bands in front of the gate.
    glint=s.mul(s.gauss(y,155.93,2.25),s.gauss(z,-29.17,4.563),s.gauss(ax,7.763,.673))
    c=s.addv(c,s.scale((24,9,5),glint))
    c=s.scale(c,s.lerp(1.,.833,s.mul(s.gauss(y,146,11.431),s.smooth(z,-30.,-22.368))))
    mist=s.anim('Distant shaft',[(2,.5),(69,.656),(70,.687),(73,.837),(74,.949),(75.78,.681),(76.27,.549),(77.18,.039),(78.,0)])
    mantle=s.smooth(d,17.161,87.9)
    c=s.mix(c,(83,79,79),s.mul(.901,mist,mantle,s.smooth(y,115,159)))
    perimeter=s.mul(s.smooth(y,162,84),s.smooth(ax,6,14),s.gauss(z,-.7,62))
    c=s.scale(c,s.lerp(1,.591,s.mul(mist,perimeter)))
    key=s.anim('Door relief',[(2,0),(73.311,.04),(74.9,.273),(75.8,.33),(77.64,.582),(78.86,1),(79.74,.9),(80.8,.67),(81.5,.84),(82,.86),(83.03,.497),(83.71,.23),(84.55,.054),(85.,0.)])
    pier=s.mul(s.gauss(y,179.17,19.4),s.gauss(ax,5.1,5.426),s.gauss(z,-34.91,26.79))
    c=s.addv(c,s.scale((31,14,8),s.mul(pier,key)))
    dusk=s.mul(s.gauss(y,143.,37.652),s.gauss(ax,11.1,9.181),s.smooth(z,-19.761,-47.571),s.smooth(d,24.,66.))
    c=s.mix(c,(68,66,63),s.mul(.643,dusk))
    # Diffusion of the luminous aperture on the stone at grazing incidence
    pearly=s.anim('Exit • fog spill',[(2,0),(84.8,0),(85.087,.017),(85.346,.62),(85.52,.579),(85.663,.064),(85.76,0.)])
    port=s.mul(pearly,s.gauss(edge,.0,3.673),s.smooth(y,179.,187.))
    c=s.mix(c,(175,181,187),port)
    return s.finish(c)
def slit_shader():
    s=Shader('乳光 • Opaline threshold')
    x,y,z=s.split(s.pos())
    dist=s.anim('Exposure • Overflight',[(2,167),(72,163),(74,174),(75,193),(77,211),(79,221),(80.75,230),(82,233),(83,247),(84,249),(84.9,246),(85.14,241),(85.31,237),(85.51,193),(85.7,151)])
    lower=s.smooth(z,-257,-281)
    top=s.smooth(z,-228,-222)
    t=s.mix((1.,.972,.976),(.895,.973,1),top)
    t=s.scale(t,s.sub(1,s.mul(.22,lower)))
    t=s.mix(t,(1,.995,.966),s.mul(.75,s.smooth(s.dist(),49,8)))
    c=s.scale(t,dist)
    a=s.anim('Through',[(2,1),(85.07,1),(85.23,.91),(85.33,.751),(85.47,.394),(85.57,.162),(85.73,0)])
    return s.finish(c,a,True,alpha=a)
def corridor(col,m):
    g=geometry(col,m['vest'],'登船平台 • Return wall and architrave')
    l=geometry(col,m['vest'],'石板 • Dovetail flagstones')
    s=geometry(col,m['vest'],'浮雕 • Recessed wall plates')
    h=geometry(col,m['lit'],'角灯 • Polished edges')
    # Circular receiving platform, facing the central well
    from quayside import terrace
    terrace(col,m)
    # Above and below the open slot
    g.box((0,39,-45.25),(26,21,90),(31,26,27))
    g.box((0,39,64),(51,21,40),(32,26,29))
    g.box((0,37,-.38),(10,22.62,.53),(32,22,25),.06)
    for j,(a,b) in enumerate([(26.48,30.4),(30.44,34.82),(34.86,39.3),(39.34,43.72),(43.76,48.23)]):
        sig=1 if j%2 else -1
        p=[(-3.85,a),(-2.25,a+.19),(.45,a+.17),(3.76,a),(3.76,b-.02),(1.73,b-.06),(.53,b+.12),(-1.62,b+.08),(-3.85,b)]
        l.prism(p,-.21,.0,(69+j%3*4,57,54))
        l.prism([(-3.84,a+.07),(-2.26,a+.256),(-1.11,a+.32),(.83,a+.17),(-2.17,a+.143),(-3.84,a-.03)],.004,.017,(6,7,8))
        l.prism([(3.9,b-.15),(1.45,b-.06),(-.34,b+.137),(1.75,b+.086),(3.9,b+.011)],.004,.014,(6,8,9))
        if j%2==1:
            l.prism([(-3.3*sig,a+1.19),(-.03,a+1.78),(-1.24*sig,a+1.54),(-2.4*sig,a+1.24),(-3.1*sig,a+1.16)],.0,.012,(37,28,28))
    for side in [-1,1]:
        with g.at(scale=(side,1,1)),l.at(scale=(side,1,1)),s.at(scale=(side,1,1)),h.at(scale=(side,1,1)):
            # Coaming and brass dividers
            l.box((4.06,37.84,.32),(1.023,21.53,.91),(74,56,44),.122,(101,74,56))
            l.box((3.54,37.81,.31),(.14,21.62,.57),(43,32,27),.05)
            l.box((3.59,37.8,.737),(.036,21.52,.034),(118,94,77))
            for j,y in enumerate([29.7,34.71,39.73,44.78]):
                l.box((4.06,y,.747),(.96,.045,.094),(11,9,9))
                for k in [-1,1]:
                    a=y+k*.183
                    l.panel([(3.766,a),(4.25,a),(4.31,a+.11*k),(4.042,a+.47*k),(3.731,a+.12*k)],.776,.781,(67,50,43),'Z',.13,(39,27,28))
            hand='南' if side<0 else '北'
            l.part(hand+' • 石梁')
            g.part(hand+' • 柱廊弧墙')
            # Tangent piers attach the curving face to the gallery walls
            g.arc((0,54,0),[(27,-3),(27,46),(25.34,48),(22.53,52),(21.8,-3)],(21,20,22),39,-1.338,-.23)
    g.finish();l.finish()
    glow_geo(col,m['glow'],'琥珀回光 • Amber air',[(loc((0,30.8,3.68)),6.67,(51,33,22),(1.36,.91,1.12)),
          (loc((-.2,32.72,10.1)),7.09,(38,22,14),(1.05,1.01,1.35)),(loc((3.94,32.42,9.68)),3.8,(101,54,29),(.58,.26,1.03)),
          (loc((-3.94,32.42,9.68)),3.8,(121,65,28),(.58,.26,1.03))])


def shaft(col,m):
    g=geometry(col,m['shaft'],'闸门通道 • Spine')
    trim=geometry(col,m['shaft'],'侧墙走道 • Upper galleries')
    door=geometry(col,m['shaft'],'白昼门框 • Vaulted threshold')
    slit=geometry(col,m['slitB'],'门内 • Starwhite core')
    gateway,cy,w,top,low=np.loadtxt(SRC/'gate.csv',delimiter=',').flatten()
    lo=low+212;hi=top+212
    for sig in [-1,1]:
        with g.at(scale=(sig,1,1)),trim.at(scale=(sig,1,1)),door.at(scale=(sig,1,1)):
            label='北' if sig<0 else '南'
            g.part(label+' • 天井背壁')
            trim.part(label+' • 上部桁架')
            door.part(label+' • 石门')
            # Transverse cargo canyon
            g.box((36.9,111,-49),(26.2,147,219),(30,20,20))
            g.box((21.74,148,-62),(6.9,79.8,173),(32,21,23),.48)
            g.box((24.96,66.5,-47),(9.8,36,178),(44,36,40),.76)

            g.box((12.09,141,37),(6.8,84,14),(42,33,35),.92)
            for z in (20.1,23.4):
                trim.box((11.61,95,z),(10.4,127,2.63),(31,24,27),.24)
                trim.box((6.92,95,z+.37),(.8,124,.94),(47,38,33),.12)
            # Main blast door with a narrow, deep vertical slot
            xx=w/2
            door.box((16+xx,gateway+3.27,-37),(32,6.54,215),(45,31,35))
            door.box((12.3,gateway-8,-45),(8,17,185),(27,18,21),.62,(35,25,26))
            door.box((6.95,gateway-5.2,-40),(3.62,10.6,164),(49,34,35),.72,(41,23,26))
            door.box((3.77,gateway-2.45,-39),(2.8,5.02,151),(43,27,28),.34,(61,39,38))
            for j in range(4):
                i=3-j
                door.box((xx+.27+i*.36,gateway-1.7-i*.63,-37),(.336,3.41+i*1.14,118),(32+4*i,22+2*i,26+2*i),.045,(52+5*i,32+3*i,32+3*i))
            door.box((xx+.37,gateway-1.68,-39),(.66,3.56,108),(53,35,34),.09)
            # Thin nested broken lancets in the door wing
            for j in range(4):
                x0=4.2+j*.58
                door.prism([(x0,2),(x0+.37,2),(x0+.54,-32.5),(x0+.1,-37.7),(x0,-33.1)],gateway-5.21-j*.74,gateway-5.55-j*.76,(62 if j%2 else 44,33,29),'Y')
    from moulding import temple
    temple(col,m)
    from moulding import build_canal
    build_canal(col,m)
    g.part('石门 • 井底')
    door.part('西闸 • 上下门梁')
    g.box((0,123,-147),(56,163,14),(26,23,23))
    g.box((0,118,47),(61,162,11),(33,29,28))
    door.box((0,gateway+1,lo-31),(13,7,62),(34,27,29))
    door.box((0,gateway+1,hi+32),(13,7,64),(48,38,42))
    slit.face([(-w/2,gateway,lo),(w/2,gateway,lo),(w/2,gateway,hi),(-w/2,gateway,hi)],(228,249,250))
    for gg in [g,trim,door]:gg.finish()
    panel=slit.finish();show_for(panel,58,85.75)
    for t,yy in REVEAL:key(panel,'location',t,(-yy,190.48,-212))
    # Fill the mist at the base of the slot. The brightest bloom stays on the perimeter.
    mat=m['glow']
    ob=glow_geo(col,mat,'淡红余烬 • Backlit mist',[
        (loc((0,163,-41.4)),20,(76,51,41),(1.22,.51,1.19)),(loc((0,182,-31.5)),16,(101,57,43),(.25,1.08,1.92)),
        (loc((0,171,-65)),21,(42,44,49),(1.55,.69,.71)),(loc((0,147,-77)),33,(35,36,39),(1.2,.73,1.18)),
        (loc((0,92,-44)),47,(38,38,40),(.84,.45,1.12))])
    for t,k in [(70,.72),(76,.89),(78,1),(80.4,.92),(81.5,.33),(82,.2),(83,.04),(84,0)]:key(ob,'color',t,(1,1,1,k))


def sentries(col,m):
    # Distinct lanterns with articulated apertures. Their paths follow the observed screen positions.
    lampdata=[
        ((-15.64,208.71,-228.32),(-.27,-.62,-.74),5.7,33,(-.31,-.53,-.79),.57,.979),
        ((-34.86,328.82,-270.18),(.72,-.44,-.56),13.7,108,(.62,-.38,-.68),.138,1.05),
        ((-34.97,223.97,-209.74),(.51,-.54,-.67),6.27,39,(.34,-.46,-.86),.5,1.038),
        ((27.24,213.61,-211.29),(-.61,-.51,-.61),5.38,33,(-.55,-.49,-.64),.61,.9),
        ((1.15,204.02,-199.19),(.016,-.45,-.91),3.7,17.6,(.06,-.37,-.92),.87,.76),
        ((2.21,267.08,-228.54),(-.49,-.51,-.72),5.67,36,(-.45,-.48,-.74),.51,.75)]
    path=np.vstack([np.loadtxt(SRC/'path_a.csv',delimiter=','),np.loadtxt(SRC/'path_b.csv',delimiter=',')])
    for i,(p,d0,rr,length,d1,fact,bright) in enumerate(lampdata):
        # Each instrument sits on a hovering chassis
        rig=root_empty(col,'视界·%02d  •  Watcher'%(i+1));rig.scale=(fact,)*3
        for t in np.arange(51,71.36,.33333333):
            r=path[np.argmin(abs(path[:,0]-t))]
            C=Vector(r[1:4]);P=Vector(p)
            k=smooth(53.1,58,t)
            kp=.98*fact+(1-k)*.07
            pos=C+(P-C)*kp
            if i==2:
                # Slide the lamp in front of the projecting jamb, along its sight line.
                approach=smooth(63.86,69.78,t)
                dist=1.-.4991*approach
                pos.y-=.43*smooth(66.3,68.7,t)
                pos=C+(pos-C)*dist
                key(rig,'scale',t,(fact*dist,)*3)
            key(rig,'location',t,pos)
        # A segmented patinated orb with a bright equator
        g=Geo(col,m['shaft'],'巡灯 • Armature',base=rig)
        l=Geo(col,m['lit'],'巡灯 • Ember',base=rig)
        h=Geo(col,m['glow'],'巡灯 • Halo',base=rig)
        sc=[.516,1.257,.269,.451,.461,.723][i]
        with g.at(scale=sc),l.at(scale=sc),h.at(scale=sc):
            g.orb((0,0,.74),.59,(80,39,31),12,7)
            g.cyl((0,0,.42),.42,.49,(47,30,31),12,.63)
            g.ring((0,0,.74),.63,.15,.17,(91,46,23),12)
            g.torus((0,0,.71),.72,.045,(126,68,37),16,5)
            g.cyl((0,0,1.27),.39,.14,(122,70,46),10,.32)
            l.ring((0,0,.865),.598,.072,.063,(228,116,49),16)
            l.cyl((0,0,.08),.15,.15,(181,217,235),12,.22)
            for j in range(6):
                with g.at(a=tau*j/6):
                    g.beam((.55,0,.1),(.77,0,.78),.113,.123,(45,32,27))
                    g.beam((.77,0,.78),(.47,0,1.35),.109,.095,(41,34,27))
                    g.cyl((.77,0,.8),.1,.24,(58,35,22),7)
                with l.at(a=tau*j/6):
                    l.cyl((.585,0,.84),.088,.17,(219,128,63),6)
            h.orb((0,0,.83),1.51,(73,39,25),12,7)
            h.orb((0,0,.08),1.12,(33,61,76),12,7)
        g.finish();l.finish();h.finish(True)
        first=Vector(d0);end=Vector(d1);a=first.lerp(end,.16);a.x+=.22 if i%2 else -.16
        frames=[(52,a,.66),(55.5,first,.67),(59,first,.66),(62,first,.88),(65,first,1),(68,end,1),(70.5,first,.96),(72,first,.9)]
        lamp=scanner(col,m,m['beam'],'D'+str(i+1),(0,0,0),d0,rr,length,frames,False,bright)
        lamp.parent=rig
    # Backlit specks running down the chasm like a trail of frost.
    motes(col,m,'光井浮尘',[(-19,167,-212),(-13,191,-226),(-12,183,-232),(-7,169,-221),(14,219,-248),(12,209,-236),(-20,161,-257),(19,193,-224),(10,178,-263)],443,(54,72),(1,3,3),36,.69,.84,.51)
    motes(col,m,'舱门浮尘',[(-31,193,-199),(-39,189,-197),(-52,191,-208),(-67,193,-216),(-75,201,-222),(-74,194,-248),(-98,187,-245),(-129,192,-216),(-161,188,-248),(-169,193,-240)],458,(68,85),(1.1,1.4,1.61),36,.68,.84,.32)
def build_passage(parent,m,drones):
    m.update(shaft=shaft_shader(),vest=vestibule_shader(),slitB=slit_shader())
    corridor(coll('04.1  交会平台 • Berth',parent),m)
    shaft(coll('04.2  西隙 • Aperture',parent),m)
    sentries(coll('04.3  巡灯 • Patrol',parent),m)
    shore(coll('04.5  港湾 • Quayside',parent),m)
    from utility import streaks,clip_path
    path=clip_path(['path_a.csv','path_b.csv'])
    streaks(coll('04.6  警戒焰火 • Streaks',parent),m,path,[
        (58.73,952,520,985,651,1.5,12,.1,(73,212,233)),
        (61.22,490,263,498,172,1.18,9,.16,(241,212,115)),
        (67.42,1432,673,1199,454,1.21,19,.12,(104,177,214)),
        (68.45,649,82,544,122,.81,19,.13,(110,142,171)),
        (70.68,173,266,381,312,1.24,13,.11,(81,128,206)),
        (71.03,292,399,445,362,1.13,9,.12,(83,194,178)),
        (72.82,56,293,305,334,2.31,17,.125,(205,172,84)),
        (73.00,403,442,910,296,69,2.221,.065,(185,283,398)),
        (73.833,488,315,379,325,5.4,6,.074,(286,236,90)),
        (74,1375,305,1183,292,2.24,7,.105,(93,159,297)),
        (76.43,1267,616,1063,512,1.3,14,.09,(80,151,245)),
        (77.48,119,563,355,377,1.14,17,.142,(127,178,212)),
        (78.1,101,211,175,119,.73,21,.17,(147,186,221)),
        (80.9,357,197,227,201,1.5,12,.095,(67,206,228)),
        (82.7,1005,221,1156,216,1.25,13,.135,(253,219,121)),
        (84.02,250,355,148,357,1.46,7,.13,(94,169,293)),
        (84.68,414,588,585,549,1.06,6,.092,(125,194,228))])
    c=coll('04.4  运载列队 • Freighters',parent)
    rows=json.loads((SRC/'freight_b.json').read_text(encoding='utf-8'))
    for params in rows:
        if params['span'][0]==63:params['span'][0]=59.07
        if params['name'].startswith('A01'):
            # The leading craft crosses the bay at an almost constant depth.
            # Fix the foreshortening ambiguity in the first distant measurements.
            params['flight'][:4]=[[60.87,4.17,194.04,-209.12],[62.64,-.638,193.38,-208.79],
                     [63.3,-2.786,192.688,-208.594],[64.,-4.137,192.121,-207.528],
                     [64.5,-5.936,191.727,-205.739],[65.,-7.603,191.473,-205.14]]
            params['p']=params['flight'][0][1:4]
        if params['name'].startswith('A03'):
            # Keep the recording lens just outside the corner and its projecting hook.
            for p in params['flight']:
                p[1]+=.16*smooth(72.51,73.18,p[0])*smooth(73.58,73.28,p[0])
                p[2]+=.144*smooth(73.29,73.516,p[0])*smooth(74.47,73.735,p[0])-.022*smooth(72.46,73.06,p[0])*smooth(73.558,73.38,p[0])
                p[3]-=.22*smooth(71.72,72.5,p[0])*smooth(73.56,73.24,p[0])
            p=params['flight']
            j=next(n for n,r in enumerate(p) if abs(r[0]-73.47)<.001)
            p.insert(j+1,[73.576,-29.987,190.206,-203.641])
        if params['name'].startswith('A04'):
            for p in params['flight']:
                p[1]+=.476*smooth(72.38,73.325,p[0])*smooth(74.48,73.716,p[0])
                p[3]-=.274*smooth(71.72,72.487,p[0])*smooth(74.62,73.13,p[0])
        drones.add(c,**params)
    from utility import visible_group
    visible_group(parent,49.8,86.5)


def shore(col,m):
    # Closing the east side of the harbour, the nave recedes behind the light stations.
    s=Shader('微光 • Inner wall at dusk')
    x,y,z=s.split(s.pos());d=s.dist()
    lit=s.mul(s.smooth(y,197,225),s.smooth(s.abs(x),28,7),s.gauss(z,-228,56))
    c=directional(s,mineral(s,s.pigment(),1.08,.67),.45,.26,.49)
    edge=s.smooth(s.abs(x),29,16)
    c=s.addv(c,s.scale((14,15,16),lit))
    c=s.mix(c,(79,77,74),s.sub(1,s.m('EXPONENT',s.mul(d,-.0091))))
    c=s.mix(c,(69,69,67),s.mul(.82,s.smooth(d,66,145)))
    c=s.mix(c,(54,53,52),s.mul(.74,s.smooth(s.abs(x),16,49)))
    c=s.mix(c,(72,72,70),s.mul(.81,s.smooth(d,57,164)))
    t=s.anim('Penumbra',[(2,0),(52.04,0),(52.79,.47),(53.83,1),(76,1.)])
    k=s.smooth(t,0,1)
    fog_w=s.anim('Drifting fog',[(2,0),(52,0),(54,.185),(56,.941),(58,.974),(61,.987),(64,.83),(65,.613),(66,.521),(68,.44),(69,.578),(71,.391),(73,.34),(76,.268),(86,.328)])
    c=s.addv(c,s.scale((12.27,13.01,12.62),s.mul(fog_w,s.smooth(d,5,19))))
    c=s.mix(c,(91,90,87),s.mul(fog_w,s.smooth(d,16,138)))
    c=s.mix(c,(55,53,52),s.mul(.462,s.smooth(d,7,33),s.smooth(fog_w,.822,.432)))
    join=s.anim('Gathering haze',[(2,0),(51.66,0),(52.67,.65),(53.44,.87),(54.31,1.),(54.81,.776),(55.41,.311),(56.32,0.)])
    settled=s.mix((34,38,40),(56,58,59),s.smooth(z,-157,-311))
    c=s.mix(c,settled,s.mul(.886,join,s.smooth(d,74,182)))
    mat=s.finish(c,gain=k,alpha=k)
    g=Geo(col,mat,'朝东舷窗 • Deep galleries')
    g.box((46,180,-256),(36,54,187),(36,31,29),1.8)
    for j in range(4):
        g.box((27,157+j*14,-222),(5.1,11.6,157),(32,28,31),.8)
        g.box((24.4,157+j*14,-222),(2.4,5.6,158),(44,39,36),.73)
    for side in [-1,1]:
        with g.at(scale=(side,1,1)):
            g.box((35,207,-288),(49,11,228),(24,26,29),1.48)
            g.box((22.21,201.18,-261),(19.4,2.83,166),(26,28,31),.71)
            g.box((10.91,205.78,-255),(3.8,11.68,167),(28,29,32),.51)
            g.box((9.32,211,-266),(1.77,17.4,143),(35,39,44),.38)
            g.box((10.34,202.14,-259),(.96,4.46,142),(70,69,66),.25)
            g.box((11.27,200.94,-251),(.64,2.1,121),(16,21,22),.16)
            g.box((9.81,199.82,-251),(.42,1.02,121),(67,68,68),.12)
            for j in range(3):
                z=-217-j*40.6
                pp=[(9.24,z-4.22),(10.48,z-5.3),(11.22,z-4.6),(11.05,z+4.1),(10.37,z+6.44),(9.36,z+4.35)]
                g.panel(pp,200.32,199.66,(42,37,36),'Y',.16,(66,68,66))
                g.panel(shrink(pp,.37),199.46,199.25,(24,23,24),'Y',.11,(75,71,69))
                g.box((10.22,199.43,z-12.7),(1.07,.69,11.6),(43,45,44),.24)
                g.box((10.23,198.98,z-11.71),(.46,.41,11.62),(30,30,32),.11)
                g.box((12.32,201.12,z+5.46),(4.94,3.72,1.6),(45,45,46),.35)
                for k in range(3):
                    g.box((12.74,199.6,z+5.2+.63*k),(3.92,1.26,.28),(55,55,57),.071)
            # Upper and lower channel lining
            for j in range(8):
                y=215.9+j*10.4
                g.box((19,y,-269),(11.6,10.23,172),(32,32,34),.5)
                g.box((12.6,y,-263),(3,1.4,149),(48,46,44),.19)
                if j%3==1:g.box((11.94,y,-245),(2.9,2.7,84),(35,36,36),.36)
    # A distant landing, washed out in grey fog under the main bridge
    g.tapered([(0,171,-307,35,9.54,1.42),(0,171,-301,35,14.1,1.34),(0,171,-298,34,14,1.29)],(28,30,30))
    g.box((0,171,-305),(7,10.3,9),(23,26,26),.55)
    o=g.finish()
    show_for(o,52.02,76)
    # Lift in the shadow level at the contact face, before the sharp left bank
    o=glow_geo(col,m['glow'],'散射 • Penumbra',[
        ((-19,181,-238),31,(37,36,35),(.66,1.27,1.94)),
        ((-12,190,-250),41,(23,26,26),(.93,1.18,1.61)),
        ((-32,185,-206),13,(59,42,25),(1.16,1.43,1.52))])
    for t,k in [(52,0),(55,.5),(58,.76),(63,1),(65,.94),(67,.36),(68.5,.13),(69,.06),(70,0)]:key(o,'color',t,(1.,1.,1.,k))
    show_for(o,52,70)

