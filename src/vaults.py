"""Moonflight • the grey city / first viaduct and lantern well."""
from utility import *
from effects import scanner
CS=10.65
def chasm_coords():
    P=clip_path(['path_c.csv']); A=clip_path(['path_b.csv'])[-1,1:4]
    return P,A-CS*np.array([-P[0,2],P[0,1],P[0,3]])
def camera_segment(cam,path,base,scale=CS,rot=-90):
    P=path.copy();P[:,1:4]*=scale
    plot_camera(cam,P,base,rot)
def city_mat():
    s=Shader('白垩 • Fortress stone, raking light')
    # The wall faces have been composed in a local basis in the lee of the viaduct.
    pos=s.source('ShaderNodeTexCoord','Object');x,y,z=s.split(pos);d=s.mul(s.dist(),1/CS)
    east,north,up=s.split(s.norm())
    c=mineral(s,s.pigment(),1.04,1.32)
    grain=s.noise(s.mult(pos,(.96,.85,1.48)),39,4,.6,.86)
    vein=s.noise(s.mult(pos,(1,.72,.56)),8.55,4,.6,.44)
    flake=s.add(.95,s.mul(.41,s.sub(grain,.5)),s.mul(.14,s.sub(vein,.5)))
    lit=s.add(.66,s.mul(.34,s.m('MAXIMUM',up,0)),s.mul(.17,east),s.mul(.1,north))
    c=s.scale(c,s.mul(lit,flake))
    # Angled opening exposes the long wall above the bronze door.
    top=s.smooth(z,-.58,1.64)
    band=s.smooth(s.sub(x,s.mul(.57,z)),3.95,6.14)
    sky=s.mul(s.smooth(y,3.1,4.24),s.smooth(y,6.66,5.45),s.smooth(x,4.98,5.74))
    beam=s.mul(s.gauss(z,2.36,3.16),s.add(.34,s.mul(.66,band)),sky)
    side=s.mul(s.smooth(y,4.9,3.8),s.gauss(z,-2.9,4.3),s.smooth(x,6.25,8.7))
    c=s.addv(c,s.scale((78,80,82),s.mul(beam,s.add(.23,s.mul(.79,east),s.mul(.42,north)),flake)),s.scale((51,50,50),s.mul(side,flake,s.ramp(north,-1,.2))))
    c=s.scale(c,s.sub(1,s.mul(.49,sky,s.smooth(z,5.2,8.2))))
    warm=s.mul(s.gauss(y,6.85,1.66),s.gauss(x,2.76,2.47),s.gauss(z,.12,3.53))
    c=s.addv(c,s.scale((30,9,7),s.mul(warm,s.add(.82,s.mul(.26,vein)))))
    c=s.addv(c,s.scale((26,9,3),s.mul(s.gauss(x,1.75,.75),s.gauss(z,-1.69,.31),s.gauss(y,4.98,1.24))))
    from aether import raking
    c=raking(s,c,pos,x,y,z,up,east,north)
    # Longer bands of grey haze collect at the lower levels of the city.
    portal=s.anim('Dissolve into daylight',[(85,.9),(85.4,.78),(86.2,.62),(86.83,.44),(87.8,.2),(89.9,.15),(90.6,.09),(92,.16),(94,.05)])
    veil=s.mul(portal,s.smooth(d,1.2,7.7),s.smooth(x,7,3.5))
    low=s.mul(s.smooth(z,.43,-3.69),s.smooth(d,3.5,9.),.68)
    fog=s.add(.047,s.mul(.35,s.smooth(d,2.4,11.6)),s.mul(.59,s.smooth(d,8.,17.6)))
    fog=s.mul(fog,s.add(.64,s.mul(.4,s.smooth(y,4.95,7.48)),s.mul(.44,s.smooth(x,8.1,18.41))))
    ash=s.mix((74,73,77),(115,117,121),s.smooth(z,-1.2,3.92))
    c=s.mix(c,ash,s.sat(s.mul(.66,veil)))
    c=s.mix(c,(90,88,88),low)
    deep=s.smooth(y,8.5,14.27)
    skylight=s.mix((95,93,94),(197,208,218),s.mul(deep,s.smooth(z,-3.81,5.58)))
    skylight=s.mix(skylight,(190,187,185),s.smooth(x,8.8,18.5))
    c=s.mix(c,skylight,s.sat(fog))
    cloud=s.mul(s.smooth(x,9.,18.),s.smooth(z,-6.7,1.3))
    c=s.mix(c,(215,212,207),s.mul(.43,cloud))
    # Intrados and relief at the edge of the shadow
    c=s.addv(c,s.scale((16,17,21),s.mul(s.gauss(x,3.68,1.28),s.gauss(y,4.38,.29),s.gauss(z,.26,1.94),s.ramp(x,2.92,4.21))))
    ap=s.anim('Outer shade',[(85,1),(86.4,1),(87.3,.28),(88.8,.26),(89.58,.37),(90.,0),(94.,0)])
    c=s.mix(c,(88,89,92),s.mul(ap,s.smooth(d,5.,11.),s.smooth(x,6.32,2.12),s.smooth(y,4.5,9.),.78))
    c=s.mix(c,(144,145,145),s.mul(s.smooth(x,9.2,14.5),s.smooth(z,3.79,.46),.38))
    c=s.scale(c,s.sub(1,s.mul(.26,s.smooth(d,5.8,1.6),s.gauss(y,5.25,1.7))))
    crossing=s.anim('Approach through white air',[(2,0),(85,.14),(85.33,.284),(85.493,.337),(85.665,.274),(85.867,.172),(86.251,.108),(86.67,.062),(87.23,0.)])
    c=s.mix(c,(167,176,183),s.mul(crossing,s.smooth(d,.314,4.16)))
    far=s.mul(s.smooth(x,10.31,14.1),s.smooth(y,-4.247,-1.113),s.smooth(y,7.961,5.912))
    c=s.mix(c,(143,142,142),s.mul(far,.466))
    c=s.mix(c,(147,148,151),s.mul(s.smooth(z,3.91,6.611),s.smooth(x,7.341,11.702),s.smooth(y,3.981,4.577),.637))
    rift=s.mul(s.smooth(x,10.781,15.115),s.smooth(y,4.914,2.647),s.smooth(z,4.026,2.871))
    c=s.mix(c,(131,128,126),s.mul(.658,rift))
    c=s.mix(c,(94,94,96),s.mul(s.smooth(x,9.639,12.931),s.smooth(z,.426,-1.354),s.smooth(y,2.179,3.308),.611))
    opp=s.mul(s.smooth(x,1.133,1.504),s.smooth(x,1.942,1.487),s.smooth(y,6.861,9.16))
    c=s.mix(c,(19,23,27),s.mul(.621,opp))
    sun=s.mul(s.smooth(y,8.44,10.161),s.smooth(y,14.26,12.441),s.smooth(z,.19,1.681),s.smooth(x,-.344,-1.12))
    c=s.mix(c,(142,146,154),s.mul(sun,.311,s.smooth(s.add(y,s.mul(z,.944)),11.79,12.482)))
    c=s.mix(c,(28,32,39),s.mul(.238,s.smooth(x,.42,-.873),s.smooth(y,11.1,8.383)))
    bed=s.mul(s.smooth(y,4.214,4.407),s.smooth(y,6.492,6.216),s.smooth(z,-1.557,-1.712),s.smooth(z,-2.609,-2.086),s.smooth(x,1.783,1.214))
    c=s.mix(c,(21,24,28),s.mul(bed,.38))
    dawn=s.mul(s.smooth(x,4.116,2.871),s.smooth(y,2.26,4.411),s.smooth(y,7.161,5.226),s.smooth(z,.418,-1.298))
    c=s.mix(c,(38,39,42),s.mul(dawn,.23))
    hues=s.mul(s.smooth(z,-.644,-2.023),s.smooth(z,-9.,-4.03),s.smooth(y,4.226,4.618),s.smooth(y,8.848,6.752),s.smooth(x,2.063,1.384))
    c=s.addv(c,s.scale((2.1,3.46,4.4),hues))
    edge=s.mul(s.smooth(x,.021,-.841),s.smooth(y,8.251,6.133),s.smooth(z,-.61,-.21))
    c=s.mix(c,(22,25,30),s.mul(.331,edge))
    return s.finish(c)
def keystone(g,x,y,z,w,h,light=False):
    # Split shield motif in three depths, finishing in a narrow lancet
    c=(61,60,61) if not light else (156,155,153)
    with g.at((x,y,z),scale=(w,w,h)):
        a=[(-.53,0),(-.55,-.29),(-.21,-.5),(-.15,-.94),(0,-1),(.15,-.95),(.23,-.51),(.55,-.29),(.53,0)]
        g.prism(a,.13,-.051,tint(c,.39),'Y')
        g.prism(shrink(a,.068),-.04,-.114,c,'Y')
        a=[(-.371,-.09),(-.35,-.28),(-.151,-.446),(0,-.637),(.29,-.332),(.396,-.24),(.372,-.09),(0,-.19)]
        g.prism(a,-.09,-.148,tint(c,.34),'Y')
        g.prism(shrink(a,.178),-.134,-.179,tint(c,.7),'Y')
        g.prism([(-.079,-.195),(-.012,-.316),(.09,-.191),(.02,-.148)],-.164,-.237,(134,99,67),'Y')
        g.box((0,-.021,.021),(1.01,.24,.074),tint(c,.92),.022)
def relief(g,x0,x1,y,z0,h,c,rev=False):
    # Main raised stone course. Upper corners are clipped in a series of curved cuts.
    w=x1-x0;cen=(x0+x1)*.5
    with g.at((cen,y,z0+(h if rev else 0)),scale=(1,1,-1 if rev else 1)):
        left=[(-w*.5,.0),(-w*.5,.34*h),(-w*.5+.012*w,.54*h),(-w*.5+.038*w,.72*h),
              (-w*.5+.091*w,.86*h),(-w*.5+.173*w,h)]
        poly=left+[(-x,z) for x,z in left[::-1]]
        for i,(k,dy,v) in enumerate([(0,-.01,.32),(.035,-.064,.78),(.067,-.083,.99),(.245,-.094,.43),(.307,-.107,.84),(.353,-.116,1)]):
            a=[(x*(1-.57*k),z*(1-k*.74)+h*.16*k) for x,z in poly]
            g.prism(a,.05,dy,tint(c,v),'Y')
        g.box((0,-.042,-.027),(w-.13,.11,.063),tint(c,.35),.009)
        for sgn in [-1,1]:
            with g.at(scale=(sgn,1,1)):
                g.prism([(w*.465,.052*h),(w*.5,.034*h),(w*.5,h),(w*.344,h),(w*.45,h*.69)],-.005,-.049,tint(c,.72),'Y')
def pillars(g,x,y,z,c,h=10):
    # Articulated narrow stone posts used to divide the lit flank into bays
    with g.at((x,y,z)):
        g.box((0,0,-h*.5),(.58,.49,h),tint(c,.51),.066)
        g.box((0,-.183,-h*.5),(.38,.33,h),tint(c,.94),.046)
        g.box((0,-.365,-h*.52),(.092,.062,h*.891),tint(c,.47),.027)
        for side in [-1,1]:
            with g.at(scale=(side,1,1)):
                p=[(.12,.067),(.43,.0),(.391,-.45),(.201,-.59),(.18,-1.44),(.521,-1.64),(.518,-1.95),(.12,-1.74)]
                g.panel(p,-.19,-.362,tint(c,.82),'Y',.14,tint(c,.49))
                g.box((.194,-.394,-.77),(.082,.074,.84),tint(c,.45),.02)
                g.box((.269,-.238,-h*.5),(.072,.164,h-.14),tint(c,.67),.024)
                g.prism([(.023,-1.546),(.33,-1.827),(.33,-1.92),(.216,-1.929),(.12,-2.43),(.071,-2.54),(.031,-2.47)],-.28,-.458,tint(c,.86),'Y')
        keystone(g,0,-.381,-.044,.35,.71,True)
def bastion(col,m):
    g=Geo(col,m['city'],'崖墙  •  North bastion')
    g2=Geo(col,m['city'],'光侧  •  Relief and parapets')
    l=Geo(col,m['lit'],'金属嵌件  •  The four lanterns')
    h=[]
    # The near, recessed end bay
    g.box((3.65,4.629,-4.233),(3.53,.381,12.025),(27,28,32),.046)
    g.box((3.41,4.417,-4.21),(3.074,.092,11.85),(32,33,36),.03)
    g.box((3.435,4.354,1.312),(3.056,.072,.181),(19,21,24),.019)
    g.box((3.435,4.357,1.688),(3.11,.129,.123),(39,39,42),.016)
    g.box((3.435,4.294,1.613),(3.11,.077,.026),(20,22,25),.01)
    g.box((3.16,4.517,-3.832),(.148,.135,10.22),(32,34,38),.021)
    keystone(g,3.15,4.198,1.772,.341,.967)
    for x in [1.887,4.344]:
        g.box((x,4.364,-4.22),(.31,.379,12.11),(17,20,24),.041)
        g.box((x,4.244,-4.21),(.192,.241,12.11),(29,34,37),.025)
        g.box((x+.084,4.166,-4.25),(.026,.116,12.03),(19,22,26),.009)
        g.tapered([(x,4.201,-5.33,.235,.223,.026),(x,4.201,-1.168,.225,.217,.023),
                   (x,4.201,-.974,.173,.167,.018),(x,4.201,1.247,.174,.161,.018),(x,4.201,1.421,.24,.206,.027),(x,4.201,1.727,.236,.213,.025)],(26,28,31))
        g.box((x,4.167,1.732),(.249,.263,.133),(35,38,41),.016)
    from junction import glyphs
    glyphs(g)
    g.part('崖墙  •  角柱')
    # The dividing pilaster, tapered prongs with dark fillets and a single amber stone
    g.box((4.937,4.576,-4.786),(1.141,.421,13.937),(30,31,33),.065)
    g.box((5.018,4.441,-3.94),(.63,.289,12.061),(40,42,44),.036)
    for i,x in enumerate([4.574,4.779,4.902,5.091,5.212,5.326]):
        width=[.19,.061,.057,.054,.069,.112][i]
        g.box((x,4.31+.008*i,-3.766),(width,.134,11.865),(20,23,27) if i%2==0 else (42,43,47),.017)
        g.box((x+.036,4.24+.008*i,-3.787),(.022,.033,11.844),(72,73,77),.009)
    xp=5.0
    for side in [-1,1]:
        with g.at((xp,4.255,2.188),scale=(side,1,1)):
            g.prism([(.064,-.234),(.215,-.132),(.22,-.327),(.114,-.52),(.114,-2.9),(.042,-2.647)],.05,-.045,(59,64,70),'Y')
            g.prism([(.103,-1.063),(.049,-.998),(.04,-.831),(.01,-.755),(.09,-.68)],-.057,-.069,(124,87,58),'Y')
    from aether import lintel,wall
    lintel(g,l)
    h.extend([((4.752,4.06,2.01),.272,(93,50,17),(1,.51,1)),((4.753,4.051,2.008),.101,(157,84,24),(1,.53,1.14))])
    wall(g2,l,h)
    from aether import make_bridge_foot
    make_bridge_foot(g2,l)
    g.finish();g2.finish();l.finish()
    set_env(col,m['glow'],'灯光 • Over the arches',h)


def flying_bridge(g,x0,x1,y,z,width,depth,c,rails=True):
    x=(x0+x1)*.5;w=x1-x0
    g.box((x,y,z-depth*.64),(w,width,depth*.73),tint(c,.71),depth*.08)
    g.box((x,y,z-depth*.18),(w,width*1.012,depth*.34),c,depth*.044)
    g.box((x,y,z-depth*.022),(w-.014,width*1.059,depth*.079),tint(c,1.23),depth*.023)
    for j in [-1,1]:
        if rails:
            for q in (x-w*.286,x+w*.354):
                g.box((q,y+j*width*.451,z+depth*.14),(.064,width*.124,depth*.3),tint(c,.91),depth*.026)
                g.box((q,y+j*width*.455,z+depth*.31),(.091,width*.163,depth*.091),tint(c,.99),depth*.027)
        g.box((x,y+j*width*.5,z-depth*.667),(w,.026,depth*.069),tint(c,.89),depth*.018)
def flier(g,x0,y,z,k,side,c):
    # a rib rising under the projecting remains of the old bridge
    with g.at((x0,y,z),scale=(k*side,k,k)):
        path=[(-.15,-1.56),(.13,-1.43),(.16,-1.104),(.19,-.93),(.24,-.766),(.33,-.614),(.49,-.447),(.642,-.364),(.865,-.28),(1.07,-.23),(1.193,-.231),(1.193,-.03),(-.15,0)]
        g.prism(path,-.241,.241,tint(c,.73),'Y')
        g.box((.636,0,.012),(1.578,.552,.224),c,.024)
        g.box((.403,0,.193),(1.211,.419,.181),tint(c,1.33),.034)
        g.box((.066,0,-.405),(.274,.671,1.493),tint(c,.84),.057)
        g.tapered([(.076,0,-1.45,.071,.36,.022),(.076,0,-1.26,.276,.521,.076),(.076,0,-1.104,.319,.711,.064)],tint(c,1.016))
        for j in [-1,1]:
            g.box((.551,j*.288,.079),(.852,.052,.131),tint(c,.8),.012)
def vault_top(col,m):
    g=Geo(col,m['city'],'顶盖 • Floating ceiling')
    l=Geo(col,m['lit'],'檐灯 • Teeth of light')
    h=[]
    from aether import eaves
    eaves(g,l,h)
    for j in [-1,1]:g.box((3.28,5.49+j*.81,3.158),(.123,1.047,.455),(60,39,32),.032)
    g.box((3.218,5.315,3.28),(.175,1.402,.386),(76,47,39),.072)
    l.orb((3.122,5.761,3.21),.047,(314,139,19),20,9,(.57,1.26,1.58))
    g.finish();l.finish();h+=[((3.057,5.719,3.214),.577,(119,54,20),(.89,1,1)),((3.571,5.51,3.253),1.715,(67,25,11),(1.71,.75,.51))]
    set_env(col,m['glow'],'穹光 • Copper canopy',h)
    for j,p in enumerate([(7.366,4.705,4.651),(10.539,4.599,4.654)]):
        scanner(col,m,m['beam'],'Eaves '+str(j+1),p,(.564,-.402,-.675),.348,1.693,fixture=False,brightness=.888)
def grey_city(col,m):
    g=Geo(col,m['city'],'深渊 • Piers in the mist')
    gi=Geo(col,m['city'],'影廊 • City in shadow')
    from arches import bridge_gear,shelters,gallery
    # Exposed canyon walls in the bright fog beyond the cantilevers
    g.box((.5,19.9,-.7),(13,1.22,35),(119,125,137))
    g.box((0,11.21,-13.947),(32.3,30.72,.743),(74,73,77))
    g.box((0,9.973,10.685),(32.4,32.33,.896),(133,139,143))
    g.box((21.21,2.304,-.701),(1.374,31.89,35.714),(158,164,168))
    g.box((12.14,-8.963,1.751),(25.721,1.152,32.113),(148,138,136))
    g.part('内井  •  高位桥台')
    # Vertical walls occupy both sides of a wide, blue-lit chasm
    g.box((-3.222,7.343,-3.174),(3.365,15.374,22.438),(26,28,32))
    g.box((3.822,11.602,-3.364),(3.928,9.977,23.934),(26,28,31))
    for sign in [1,-1]:
        p=1.921 if sign==1 else -1.365
        with g.at((p,0,0),scale=(sign,1,1)):
            for j in range(5):
                y=7.13+j*1.695
                g.part(('东' if sign>0 else '西')+f'  •  壁柱 {j+1}')
                g.box((.198,y,-2.503),(.64,1.661,16.679),(48,49,54),.11)
                g.box((-.121,y,-3.371),(.102,1.367,15.379),(35,40,48),.03)
                g.box((-.109,y-.782,-1.911),(.259,.164,18.114),(53,55,61),.032)
                g.box((-.2,y-.688,-5.47),(.167,.084,9.536),(32,33,38),.037)
                for z in [-2.58,-.629,1.336,3.285]:
                    q=[(y-.682,z),(y-.519,z+.18),(y+.036,z+.26),(y+.578,z+.184),(y+.663,z),(y+.663,z-.784),(y+.621,z-1.102),(y+.112,z-1.42),(y-.523,z-1.157),(y-.699,z-1.081)]
                    g.panel(q,-.088,-.187,(37,40,43),'X',.089,(59,61,63))
                    g.box((-.203,y,z-.711),(.101,1.141,.059),(33,36,41),.023)
            for j in range(3):
                y=8.82+j*3.337
                g.box((-.16,y,-4.121),(.648,.518,14.732),(50,51,55),.048)
                g.box((-.318,y,-4.93),(.459,.241,11.578),(34,36,37),.035)
                g.box((-.436,y-.209,-4.29),(.157,.146,12.743),(54,56,56),.05)
                g.box((-.327,y,2.16),(.498,.477,1.838),(39,41,46),.071)
                g.box((-.327,y,1.359),(.528,.549,.187),(63,67,69),.047)
    g.P=[(x,y+.65*smooth(7.85,6.1,y)*smooth(4.,5.3,y) if x>1.1 and y>4. and y<8. else y,z) for x,y,z in g.P]
    # The dissected wall closest to the exit, on the left
    gi.box((-2.031,2.72,-4.839),(2.141,3.22,12.284),(26,30,32),.083)
    gi.box((-1.314,3.566,-5.442),(1.186,1.61,13.099),(32,33,36),.104)
    gi.box((-1.457,4.372,-5.438),(1.295,1.42,12.785),(27,28,33),.054)
    gi.box((-1.411,1.387,-5.425),(1.293,.752,12.44),(34,37,41),.066)
    for j,x in enumerate([-1.143,-.986,-.841]):
        gi.box((x,3.31+j*.111,-4.083),(.156,2.819-j*.293,9.617),(34,36,37),.051)
        gi.box((x,1.953+j*.261,-4.044),(.092,.117,9.789),(53,54,57),.027)
    gi.box((-.826,2.363,.655),(.091,.062,.092),(80,70,58),.019)
    l=Geo(col,m['lit'],'边灯 • Side lantern');l.orb((-.794,2.327,.695),.03,(261,139,49),16,7,(1.1,.84,1.25))
    gi.part('西井  •  下部旧券')
    # Recesses/arches at stage left
    for j,y in enumerate([5.266,6.856,8.451]):
        gi.box((-1.394,y,-4.55),(1.066,1.605,8.752),(34,36,38),.103)
        gi.box((-1.387,y,-.269),(1.201,1.683,.182),(31,34,37),.039)
        gi.box((-.818,y,-.199),(.177,.869,.053),(51,52,53),.019)
        gi.box((-1.117,y-.79,-4.457),(.773,.176,8.574),(29,33,37),.027)
        gi.box((-.813,y-.779,-.893),(.295,.208,1.242),(36,40,41),.041)
        gi.box((-.803,y-.799,-.491),(.313,.34,.369),(43,44,46),.062)
    gi.box((-1.461,8.018,-.238),(1.309,.291,.166),(40,41,47),.026)
    gi.box((-1.14,8.026,-.106),(.079,.216,.181),(34,38,42),.019)
    gi.box((-1.584,7.942,-.034),(.899,.112,.064),(42,41,42),.014)
    flier(gi,-1.432,9.974,-.164,.52,1,(41,44,44))
    gallery(gi)
    g.part('上桥  •  檐下')
    # Slender transverse bridges above and below
    flying_bridge(g,-2.467,2.45,4.042,1.748,.563,.269,(27,30,34))
    bridge_gear(g,-2.467,2.45,4.042,1.748,.563,.269,True)
    for x in [-1.99,-.488]:
        g.box((x,3.962,1.968),(.178,.292,.445),(27,29,33),.021)
        g.box((x,3.922,2.177),(.156,.267,.049),(34,37,41),.009)
        g.box((x+.161,3.913,1.859),(.073,.227,.237),(30,32,36),.014)
        g.beam((x+.23,3.915,1.78),(x+.17,3.915,1.94),.068,.1,(18,20,23))
    for x in [.961,1.37,1.808]:
        g.box((x,3.853,1.775),(.055,.062,.145),(25,27,30),.007)
    g.box((1.379,3.851,1.804),(.881,.039,.041),(32,35,37),.009)
    g.part('深井  •  天桥')
    flying_bridge(g,-1.785,1.931,8.788,1.918,.38,.184,(35,41,48),False)
    flying_bridge(g,-1.44,1.93,8.775,-1.932,.274,.342,(37,37,38),False)
    bridge_gear(g,-1.44,1.93,8.775,-1.932,.274,.342)
    for y in [8.659,8.799,8.884]:
        g.box((.277,y,-1.942),(3.193,.024,.042),(73,76,77),.007)
    for x in [1.368,1.558]:
        g.beam((x,8.819,-2.13),(x+.139,8.819,-2.754),.078,.122,(35,39,41))
    g.part('远井  •  望楼断券')
    flier(g,-1.442,13.997,2.149,1.335,1,(28,32,42));flier(g,1.873,13.98,2.114,.524,-1,(31,34,36))
    g.box((.677,14.043,2.117),(2.262,.336,.135),(17,21,26))
    flier(g,1.764,11.992,1.068,.832,-1,(32,35,39))
    g.part('北岸  •  脊塔群')
    # The distant city, nearly lost in the northern aperture.
    for j in range(8):
        x=-2.136+j*.55
        z=1.062+1.436*sin(4.12*j)
        y=14.82+2.144*cos(2.64*j)
        if -1.1<x<.53:z-=.19
        g.tapered([(x,y,-12,.65,.889,.116),(x,y,-.7,.719,.773,.138),(x,y,z-.327,.631,.753,.094),(x,y,z,.5,.635,.045)],(32,36,39))
        g.box((x,y,z-.123),(.572,.656,.338),(44,46,51),.061)
    from junction import cantilever,far_city
    cantilever(gi)
    far_city(g,l)
    shelters(g,l)
    g.finish();gi.finish();l.finish()
    set_env(col,m['glow'],'翼灯 • West light',[((-.781,2.237,.682),.247,(102,61,17),(1,.76,1))])


def walkway(col,m):
    g=Geo(col,m['city'],'下层高架 • Lower viaduct')
    l=Geo(col,m['lit'],'回光 • Foot of the ramp')
    g.box((.154,5.362,-1.981),(3.803,2.014,.365),(30,29,32),.043)
    g.box((.159,5.385,-1.799),(3.813,2.088,.081),(45,37,34),.017)
    g.box((.17,4.381,-1.957),(3.815,.077,.029),(53,45,39),.012)
    g.box((.17,4.341,-1.838),(3.869,.099,.051),(31,32,37),.012)
    g.box((.17,4.348,-2.091),(3.863,.158,.061),(40,39,39),.011)
    for j in range(8):
        y=4.366+j*.255
        g.box((.126,y+.117,-1.771),(3.819,.249,.056),(36+2*(j%3),33,37),.01,(49,48,47))
        for x in [-.826,.674,2.174]:
            p=[(x-.71,y+.231),(x-.623,y+.165),(x-.633,y+.082),(x-.466,y+.014),(x+.512,y+.014),(x+.721,y+.113),(x+.609,y+.178),(x+.701,y+.226)]
            g.panel(p,-1.754,-1.742,(38,34,36),'Z',.067,(23,21,24))
    for sy in [4.456,4.617,5.194,5.245,5.96,6.106,6.226,6.347]:
        g.box((.2,sy,-1.734),(3.828,.029,.044),(23,20,23),.009)
        g.box((.2,sy-.018,-1.722),(3.828,.009,.022),(66,57,49),.005)
    for sy in [4.518,6.277]:
        for x in [-.715,.23,1.175]:
            g.box((x,sy,-1.707),(.93,.103,.071),(48,41,42),.021)
            g.box((x,sy,-1.683),(.756,.089,.045),(29,28,30),.009)
            g.box((x,sy,-1.662),(.706,.047,.023),(40,38,37),.007)
            for d in [-.42,.42]:
                g.cyl((x+d,sy,-1.665),.024,.024,(32,32,32),10)
    g.box((1.784,4.552,-1.719),(.217,.328,.361),(61,38,32),.048)
    g.box((1.742,4.387,-1.675),(.078,.053,.155),(80,48,32),.022)
    l.orb((1.706,4.351,-1.664),.055,(314,137,22),16,8,(.458,.68,1.28))
    from arches import service
    service(g)
    g.finish();l.finish()
    set_env(col,m['glow'],'航标光晕 • Viaduct',[
        ((1.67,4.347,-1.666),.175,(138,48,12),(1,1,1.34)),((1.61,4.212,-1.654),.289,(62,17,4),(1,.87,1.04))])
def archway(col,m):
    from transom import portal
    portal(col,m)
def near_bay(col,m):
    g=Geo(col,m['city'],'近景 • Passing pilaster')
    from junction import pier
    pier(g)
    g.finish()
def city_lights(col,m,path):
    from arches import lookout
    g=Geo(col,m['city'],'探照灯  •  晶体托架')
    l=Geo(col,m['lit'],'探照灯  •  睛')
    for j,(p,d,r,L,brightness) in enumerate([((1.554,8.258,.407),(-.719,-.317,-.978),.522,3.202,1.153),((-1.011,10.208,1.503),(.64,-.51,-1.024),.427,3.267,1.211)]):
        lookout(g,l,p,d,1 if j==0 else -1)
        scanner(col,m,m['beam'],'G%d'%(j+1),p,d,r,L,None,False,brightness)
    g.finish();l.finish()
    # Interspersed bluish air softens the far outline and brightens toward the sky.
    mist=set_env(col,m['glow'],'浮雾 • Between arches',[
        ((.31,10.46,.66),1.55,(73,90,106),(1.013,.82,2.209)),
        ((.18,9.834,-3.869),2.154,(82,80,78),(.988,.581,1.567)),
        ((.27,13.069,2.007),2.642,(81,98,117),(.937,.411,1.69)),
        ((-.514,7.481,.932),1.15,(35,40,46),(.81,1.085,1.721)),
        ((14.45,1.946,.516),5.4,(46,43,42),(.51,1.,1.18))])
    for t,k in [(85,.004),(86,.09),(86.667,.07),(87.17,.38),(89.6,.74),(90.5,1),(93.8,.86),(95.1,.09)]:key(mist,'color',t,(1,1,1,k))
    # Catch the stray flecks revolving above the broken bridge and the towers.
    from arches import light_dust
    light_dust(col,m)
    # Faint ice sparks suspended in the gorge
    dustobjs=long_dust(col,m,'灰港',[((1.266,2.94,.463),(.183,9,-1.213),.49,236,.048),((.94,6.56,-.371),(-.65,4.8,-1.92),.5,211,.037),
        ((2.117,3.791,-.527),(.257,-.083,6.52),.29,156,.052),((-.681,5.993,-.345),(.133,-.064,4.27),.37,185,.081),
        ((1.167,5.74,-.826),(-2.631,.11,.09),.11,201,.046),((1.027,10.44,.782),(-.76,.26,4.53),.381,195,.098)],24)
    for i,ob in enumerate(dustobjs):
        for t,k in [(85,.026),(86.35,.043),(87,.097),(89.45,.134),(90.7,.151),(91.7,.104),(93.38,.059),(94.12,.019)]:
            key(ob,'color',t,(1.,1.,1.,k*(1 if i==0 else .68)))
    streaks(col,m,path,[
        (85.47,806,118,716,38,1.5,1.8,.152,(69,99,169)),(86.5,1501,801,1307,711,1.29,3.91,.19,(94,199,247)),
        (86.84,1198,522,1266,523,3.58,1.31,.12,(88,253,223)),(87.15,824,172,604,248,1.44,1.79,.18,(171,204,248)),
        (87.59,261,245,309,193,1.18,2.41,.18,(138,191,229)),(87.71,1414,498,1242,506,1.29,2.41,.165,(112,161,244)),
        (88.27,558,347,771,211,2.71,1.66,.145,(234,187,124)),(88.51,526,121,347,239,15.4,1.772,.066,(374,348,257)),
        (88.64,1320,644,1136,610,1.17,2.18,.11,(96,177,266)),(89.23,691,116,432,295,2.2,1.86,.108,(99,153,225)),
        (89.51,1157,499,1750,474,10.71,1.45,.146,(125,195,355)),(89.54,1261,753,1415,787,2.13,3.479,.102,(247,214,115)),
        (90,264,166,308,159,1.09,2.34,.18,(210,229,293)),(90.64,111,336,366,305,1.24,1.35,.18,(64,128,215)),
        (91.44,1251,138,1361,113,2.12,2.74,.144,(73,198,191)),(91.68,198,432,313,402,2.23,2.521,.175,(124,222,224)),
        (92.257,292,346,225,350,1.61,1.39,.169,(78,117,215)),(93.46,957,137,1163,207,1.6,1.18,.12,(77,176,246)),
        (94.006,1248,250,1273,253,3.8,1.6,.142,(152,246,338))])
def build_vault(parent,m,cam):
    path,base=chasm_coords()
    camera_segment(cam,path[1:],base)
    root=field_root(parent,'中心 • 过桥坐标',base,-90,CS)
    m['city']=city_mat()
    bastion(coll('05.1  飞券 • Buttresses',parent),m)
    vault_top(coll('05.2  顶盖 • Upper city',parent),m)
    grey_city(coll('05.3  旧桥 • Arches in the fog',parent),m)
    walkway(coll('05.4  长桥 • Gangway',parent),m)
    archway(coll('05.5  红舱 • Ramp entrance',parent),m)
    near_bay(coll('05.6  近柱 • Foreground',parent),m)
    city_lights(coll('05.7  巡光 • Haze',parent),m,path)
    adopt(parent,root)
    visible_group(parent,85.067,100.94)
    for name,t in [('05.1',93.5),('05.5',100.36666667),('05.2',95.53),('05.3',95.03),('05.4',95.53),('05.6',94.86)]:retire(next(c for c in parent.children if c.name.startswith(name)),t)

