"""Upper gallery, the two bursts, and the return to daylight."""
from utility import *
from blue import bridge_coords,DS,ceiling_lens
from vaults import camera_segment
from interior import deck_panel
X=-.249
SLOPE=.389
FLOOR=-1.458
Y0=.551
DECK=3.496
def gallery_coords():
    _,B=bridge_coords()
    return clip_path(['path_g.csv']),B+DS*np.array([26.44,0.,25.21])
def gallery_stone():
    s=Shader('冷霜 • Basalt gallery')
    p=s.source('ShaderNodeTexCoord','Object');x,y,z=s.split(p)
    nx,ny,nz=s.split(s.norm())
    ax=s.abs(s.sub(x,X))
    d=s.mul(s.dist(),1/DS)
    n=s.noise(s.mult(p,(1.13,1.529,1.813)),55.733,3,.521,.133)
    veins=s.noise(s.mult(p,(1.36,3.17,1.714)),7.321,3,.619,.513)
    surface=s.pigment()
    c=mineral(s,surface,1.07,1.274)
    go=s.smooth(y,1.246,4.32)
    c=s.scale(c,s.add(.423,s.mul(.147,s.abs(nx)),s.mul(.152,s.abs(ny)),s.mul(.326,s.abs(nz)),s.mul(.283,s.sub(n,.5))))
    c=s.mult(c,(.745,.876,1.031))
    c=s.scale(c,s.add(.961,s.mul(.351,s.sub(veins,.5))))
    # Diffuse silver key from the cross passage falls on the carved arch
    lamp=s.mul(s.smooth(x,2.577,-.511),s.gauss(y,2.54,.714),s.gauss(z,1.433,1.623))
    wall=s.mul(s.gauss(y,-2.79,.39),s.gauss(x,-.887,1.467),s.gauss(z,.004,1.385))
    light=s.mul(s.add(s.mul(1.62,lamp),s.mul(1.51,wall)),s.smooth(z,-1.332,.338))
    grain=s.add(.74,s.mul(.28,n),s.mul(.24,veins))
    c=s.addv(c,s.scale(s.addv(s.scale(c,1.29),(21,18,15)),s.mul(light,grain)))
    block=s.mul(s.smooth(x,1.011,3.574),s.smooth(y,1.625,.671))
    c=s.mix(c,s.mult(c,(.441,.524,.63)),block)
    fade=s.smooth(z,-.773,-2.112)
    c=s.mix(c,(5,13,23),s.mul(.84,fade))
    c=s.scale(c,s.sub(1,s.mul(.277,s.smooth(x,1.264,3.122))))
    # Stray backscatter from the lift and the cool lamps overhead
    behind=s.smooth(x,1.528,3.851)
    c=s.addv(c,s.scale((1,9,15),s.mul(behind,s.smooth(z,-.8,1.7))))
    c=s.addv(c,s.scale((7,35,44),s.mul(s.gauss(y,2.461,.726),s.gauss(x,-1.006,.462),s.gauss(z,1.934,.373))))
    top=s.mul(s.gauss(x,X,1.276),s.gauss(z,7.766,.431),s.gauss(y,15.197,1.354))
    c=s.addv(c,s.scale((11,51,74),top))
    # Streaks of indirect daylight on the polished upper run
    floor=s.mul(s.smooth(s.abs(nz),.69,.899),s.smooth(y,.76,2.394))
    c=s.mix(c,s.mult(c,(.526,.593,.598)),floor)
    fly=s.anim('Surface gleam',[(2,.01),(138,.026),(141.458,.04),(142.64,.94),(143.333,1.),(144.5,.94),(145.833,.962),(146.833,.733),(147.5,.304),(148.87,.34),(150,.639)])
    glint=s.mul(fly,s.smooth(y,1.388,6.14),s.gauss(x,X,.862),s.smooth(s.abs(nz),.65,.88))
    main=s.add(s.mul(.446,s.abs(nz)),s.mul(.103,s.abs(nx)),.567)
    sky=s.addv(s.scale(c,1.521),(32,32,29))
    flare=s.mul(s.add(.441,s.mul(1.513,s.smooth(d,1.283,5.322))),main,grain)
    c=s.addv(c,s.scale(sky,s.mul(glint,flare)))
    c=s.addv(c,s.scale((19,22,25),s.mul(s.smooth(y,10.777,15.563),s.smooth(z,1.672,3.42),grain)))
    # Dark corners in the turn, cooler central run, low-level atmospheric perspective
    c=s.mix(c,s.mult(c,(.663,.839,.891)),s.mul(s.smooth(z,2.46,.7),s.smooth(ax,.762,1.653)))
    rim=s.mul(s.pow(s.inv(s.facing()),3.44),s.add(.2,s.mul(.8,s.smooth(y,3.216,11.64))))
    c=s.addv(c,s.scale((7,8,10),rim))
    flash=s.anim('Pressure flash',[(2,0),(144.6333,0),(144.65,1),(144.776,.921),(144.833,.31),(144.92,0),(145.75,0),(145.77,1),(145.867,.784),(145.883,.343),(145.92,0)])
    c=s.addv(c,s.scale((94,35,7),s.mul(flash,s.gauss(y,7.823,2.171),s.add(.24,s.mul(.9,s.abs(nz))))))
    fog=s.mul(s.smooth(d,3.183,17.326),.761)
    mist=s.mix((28,42,64),(83,83,87),s.smooth(y,5.71,15.16))
    c=s.mix(c,mist,fog)
    c=s.mix(c,(35,48,58),s.mul(.289,s.smooth(d,3.29,8.186),s.smooth(y,4,1.37)))
    fill=s.mul(s.smooth(x,1.796,.323),s.smooth(y,-2.38,-2.806),s.gauss(x,-1.037,1.642),s.gauss(z,.019,1.173),s.abs(ny),s.smooth(d,1.97,4.217))
    c=s.addv(c,s.scale((79,76,73),fill))
    c=s.addv(c,s.scale((34,26,19),s.mul(lamp,s.smooth(z,-.287,.582))))
    # The recesses are in shadow until light from the next hall catches their outer bevels.
    channel=s.mul(s.smooth(y,1.2,5.2),s.smooth(ax,.24,.922),s.smooth(y,15.43,12.64))
    c=s.mix(c,s.mult(c,(.547,.678,.718)),channel)
    c=s.addv(c,s.scale((37,32,27),s.mul(s.smooth(y,9.,13.32),s.gauss(x,X,.645),s.abs(nz),s.smooth(z,2.432,3.53))))
    c=s.addv(c,s.scale((44,42,39),s.mul(s.smooth(y,11.71,15.566),s.gauss(ax,1.128,.37),s.abs(nx),s.smooth(z,3.12,4.6))))
    # A broad highlight runs toward the aperture, split by the incised metalwork.
    peep=s.anim('Door reflection',[(2,0),(140.8,.0),(141.33,.29),(141.83,.92),(142.45,1.),(142.93,.72),(143.9,.14),(145.,.112),(146.3,.715),(146.76,.84),(147.566,.713),(148.81,.317),(149.67,.13)])
    wall_rim=s.mul(s.gauss(y,11.436,4.986),s.gauss(ax,1.244,.411),s.smooth(z,1.441,4.12))
    c=s.addv(c,s.scale((17,17,16),wall_rim))
    broad=s.mul(s.gauss(x,X,.318),s.smooth(y,1.9,4.313),floor)
    gleam=s.mul(broad,s.add(.487,s.mul(.67,s.smooth(d,1.981,4.329))),s.mul(peep,grain))
    pearl=s.mul(broad,s.smooth(d,3.116,5.811),s.smooth(y,8.119,5.924))
    c=s.addv(c,s.scale((41,37,32),gleam),s.scale((64,59,48),s.mul(pearl,peep)))
    center=s.mul(s.gauss(x,X,.429),s.smooth(y,1.977,2.316),floor)
    c=s.mult(c,s.mix((1,1,1),(.923,.861,.793),center))
    grit2=s.noise(s.mult(p,(1.332,1.759,1.041)),17.31,5,.672,.251)
    sparkle=s.add(s.mul(.544,s.sub(n,.49)),s.mul(.814,s.sub(grit2,.498)))
    c=s.scale(c,s.add(1,s.mul(center,sparkle)))
    c=s.scale(c,s.sub(1,s.mul(.341,s.gauss(ax,.819,.463),s.smooth(y,2.733,4.014),s.smooth(y,12.94,7.611),floor)))
    c=s.scale(c,s.sub(1,s.mul(.181,s.gauss(ax,.433,.078),s.smooth(y,2.366,4.816),s.smooth(y,15.818,13.446))))
    # Each transporter has a small, soft penumbra moving with it across the ramp.
    total=0
    for i,entry in enumerate(json.loads((SRC/'cargo_g.json').read_text('utf8'))):
        tr=entry['flight']
        radius=entry['size']
        tx=s.anim('Cargo %02d • transverse'%(i+1),[(row[0],row[1]) for row in tr])
        ty=s.anim('Cargo %02d • advance'%(i+1),[(row[0],row[2]) for row in tr])
        penumbra=s.mul(s.gauss(s.sub(x,tx),0,1.11*radius),s.gauss(s.sub(y,ty),-.098,1.242*radius))
        start,end=entry['span']
        phase=s.anim('Cargo %02d • lift'%(i+1),[(start-.187,0.),(start+.121,1.),(end-.066,1.),(end+.016,0)])
        total=s.add(total,s.mul(penumbra,phase))
    c=s.scale(c,s.sub(1,s.mul(.533,s.sat(total),floor)))
    return s.finish(c)
def round_gate(g,w,bt,z0,ht,side,depth,lit=False,blocks=True):
    color=(84,88,94) if lit else (23,34,48)
    with g.at((0,0,z0),scale=w):
        D=depth/w;B=(bt-z0)/w;S=side/w;H=(ht-z0)/w
        hue=(42,50,59) if lit else (19,26,39)
        if blocks:
            for k in range(24):
                a=pi*k/24;b=pi*(k+1)/24
                x0=cos(a);x1=cos(b)
                g.prism([(x0,sin(a)),(x1,sin(b)),(x1,H),(x0,H)],0,D,hue,'Y')
            for s in (-1,1):
                with g.at(scale=(s,1,1)):
                    g.box(((S+1)*.5,D*.5,(H+B)*.5),(S-1.001,D,H-B),hue)
                    g.box((1.272,D*.5,(H+B)*.5),(.373,D+.076,H-B-.048),tint(hue,1.183),.017)
                    g.box((1.568,.074,(H+B)*.5),(.132,.248,H-B-.221),tint(hue,.762),.018)
        with g.at((0,.012,0),pi/2,axis='X'):
            g.arc((0,0,.0),[(.973,-D),(.973,.047),(1.008,.083),(1.062,.092),(1.12,.073),(1.168,.074),(1.19,.054),(1.19,-D)],tint(color,.91),57,0,pi)
            for r,o,wd,h,k in [(1.013,.105,.014,.014,1.253),(1.032,.113,.017,.015,1.081),(1.091,.086,.092,.008,.681),(1.138,.101,.017,.026,1.134),(1.156,.078,.009,.017,.7),(1.184,.071,.023,.054,1.)]:
                g.ring((0,0,o),r,wd,h,tint(color,k),56,0,pi)
            for j in range(7):
                a=j*pi/7+.018;b=(j+1)*pi/7-.018
                g.ring((0,0,.092),1.091,.073,.012,tint(color,.716 if j%2 else .811),12,a,b)
                g.ring((0,0,.101),1.091,.065,.014,tint(color,1.18),9,a+.034,b-.037)
                g.ring((0,0,.111),1.091,.058,.011,tint(color,.862),9,a+.042,b-.046)
                with g.at(a=j*pi/7):
                    g.box((1.096,0,.087),(.117,.027,.037),tint(color,1.1),.006)
                    g.prism([(1.05,0),(1.093,-.031),(1.124,0),(1.093,.031)],.108,.118,tint(color,1.23))
            g.prism([(-.084,1.202),(-.046,1.013),(0,.956),(.047,1.017),(.096,1.2),(0,1.252)],-.085,.158,tint(color,.88))
            g.prism([(-.061,1.19),(-.028,1.031),(0,.982),(.036,1.048),(.071,1.19),(0,1.227)],.149,.167,tint(color,1.113))
        for s in (-1,1):
            with g.at(scale=(s,1,1)):
                g.box((1.125,D*.46,B*.5),(.327,D+.085,-B+.066),tint(color,.629),.018)
                g.box((1.083,-.03,B*.5),(.196,.135,-B+.041),tint(color,.878),.008)
                g.box((1.09,-.038,-.026),(.259,.242,.059),tint(color,.963),.012)
                g.box((1.088,-.058,.017),(.247,.198,.021),tint(color,1.162),.003)
                g.box((1.105,-.069,-.133),(.273,.156,.156),tint(color,.934),.006)
                with g.at((1.103,-.147,-.143),pi/2,axis='X'):
                    g.cyl((0,0,.0),.053,.016,tint(color,1.147),18)
                    g.ring((0,0,.015),.047,.006,.012,tint(color,.714),18)
                g.prism([(.982,-.161),(1.21,-.167),(1.207,-.135),(1.189,-.101),(1.155,-.087),(1.137,-.127),(1.086,-.142),(1.041,-.114),(1.02,-.08)],-.139,-.161,tint(color,.741),'Y')
                g.box((1.108,-.079,-.529),(.252,.123,.609),tint(color,.638),.023)
                g.box((1.104,-.088,-.387),(.23,.132,.343),tint(color,.921),.011)
                key=[(-.13,.168),(-.037,.146),(.0,.161),(.063,.143),(.114,.164),(.113,.114),(.058,.101),(.031,.064),(.026,-.097),(.038,-.128),(.068,-.153),(.123,-.181),(.13,-.203),(-.117,-.203),(-.086,-.181),(-.02,-.143),(-.013,-.066),(-.022,.072),(-.066,.107),(-.127,.129)]
                with g.at((1.105,-.161,-.399)):
                    g.prism(key,.012,-.016,tint(color,.446),'Y')
                    g.prism(shrink(key,.007),-.013,-.032,tint(color,.97),'Y')
                g.box((1.108,-.107,-.605),(.263,.121,.153),tint(color,.795),.032)
                g.prism([(1.015,-.569),(1.16,-.573),(1.171,-.618),(1.129,-.671),(1.118,-.674),(1.056,-.626)],-.169,-.183,tint(color,.72),'Y')
                g.box((1.107,-.026,-.766),(.286,.203,.188),tint(color,.572),.027)
                if B<-.845:
                    g.box((1.132,-.036,B*.5-.423),(.291,.218,-.833-B),tint(color,.597),.015)

def elbow(col,m):
    g=Geo(col,m['gallery'],'闸口 • The turning room')
    # At right angles to the upper flight the small gate looks back into the shaft.
    with g.at((2.856,.013,0),pi/2):
        round_gate(g,1.35,-1.941,-.456,2.514,3.762,.311)
        g.box((.0,.25,-2.133),(6.496,1.05,.489),(16,23,32),.025)
        for j in [-1,1]:
            g.box((1.82*j,.201,.09),(.882,.869,3.73),(17,26,41),.133)
            g.box((1.615*j,.132,.49),(.341,.762,2.96),(21,36,49),.044)
            g.box((1.535*j,.041,.57),(.089,.723,2.34),(27,43,55),.012)
        g.box((0,.301,1.527),(4.941,1.433,1.134),(21,36,47),.085)
        g.box((0,.045,.903),(3.912,.875,.235),(29,41,51),.048)
        g.box((0,.134,.861),(3.49,.948,.056),(22,34,42),.017)
    # Blocked off arches far side and left wall catch the blue and silver spill.
    for x,y,a,sz in [(-2.556,.012,pi/2,1.685),(-.186,-2.803,pi,1.622)]:
        with g.at((x,y,0),a):
            round_gate(g,sz,-2.11,-.512,2.511,3.32,.281,False,False)
            g.box((0,.304,.111),(6.631,.434,4.772),(29,41,56),.021)
            g.box((-.771,.102,.164),(1.491,.144,3.681),(23,31,44),.011)
            g.box((.775,.099,.164),(1.517,.141,3.684),(25,33,46),.01)
            g.box((.042,-.022,-.081),(.096,.222,4.486),(29,41,54),.009)
            g.box((.065,-.077,-.081),(.043,.168,4.486),(37,49,67),.012)
            g.box((0,-.007,-1.659),(6.63,.341,.32),(41,49,59),.037)
            g.box((0,-.028,-1.413),(6.54,.095,.197),(23,29,36),.019)
            for j in [-1,1]:
                g.box((2.069*j,.048,.251),(.497,.394,4.56),(26,39,53),.046)
                g.box((2.21*j,-.131,.319),(.304,.364,4.109),(21,32,44),.022)
                g.box((1.648*j,-.162,1.471),(.995,.682,.151),(33,47,62),.011)
                g.tapered([(1.881*j,.018,.611,.109,.43,.021),(1.863*j,-.041,1.145,.306,.574,.033),(1.648*j,.012,1.511,.891,.661,.084)],(34,44,56))
            g.box((0,-.03,1.748),(6.532,.436,.532),(26,39,52),.076)
    with g.at((X,2.791,.0)):
        round_gate(g,1.587,-1.762,1.017,5.426,3.477,.383,True)
        for j in [-1,1]:
            g.box((2.513*j,.328,1.294),(.621,.724,5.884),(26,35,49),.046)
            g.box((2.242*j,.018,1.177),(.263,.464,4.815),(24,32,45),.018)
            g.box((2.103*j,.088,1.488),(.08,.393,5.26),(38,47,57),.018)
    g.box((0,.174,2.431),(6.962,5.735,.738),(19,31,46),.044)
    g.box((0,.091,2.139),(6.435,5.41,.173),(27,37,51),.037)
    g.box((.134,0,2.058),(5.88,.362,.283),(35,44,59),.041)
    g.box((.123,0,1.949),(5.91,.104,.132),(23,35,46),.012)
    g.box((X,0,2.101),(.48,5.421,.355),(26,36,47),.023)
    for j in range(4):
        with g.at((X,0,1.999),j*pi/2):
            for i in range(3):
                g.ring((0,0,-.017*i),1.643+.08*i,.049,.024,(25,37,49),23,.013,1.548)
    g.box((-.999,2.456,1.99),(.632,.571,.287),(35,47,56),.025)
    g.cyl((-1.016,2.491,1.899),.221,.162,(38,49,67),18)
    g.ring((-1.016,2.491,1.847),.149,.044,.068,(17,31,46),18)
    g.finish()
    ceiling_lens(col,m,(-1.014,2.491,1.816),'中庭 • Guide lamp',.113)
    g=Geo(col,m['gallery'],'小厅 • Cross passage')
    y=-1.242
    g.box((0,0,-2.111),(5.814,5.71,.809),(19,27,36),.031)
    g.box((X,-1.07,-1.573),(3.991,3.596,.429),(30,41,54),.043)
    g.box((X,-1.043,-1.334),(1.982,3.327,.207),(46,54,63),.026)
    for i in range(3):
        deck_panel(g,X-.384,X+.384,-2.702+i*1.083,-2.702+(i+1)*1.083,-1.244,(73,78,88),i)
    for side in [1,-1]:
        with g.at((X,0,-1.233),scale=(side,1,1)):
            g.box((.451,-1.104,-.028),(.134,3.31,.096),(24,32,42),.012)
            g.box((.452,-1.104,.006),(.046,3.341,.039),(72,61,52),.004)
            g.box((.486,-1.104,-.009),(.015,3.357,.059),(51,63,79),.005)
            for j in range(3):
                y=-2.716+j*1.082
                g.box((.737,y+.541,-.101),(.452,1.072,.204),(53,63,72),.016)
                g.box((.923,y+.541,-.064),(.082,1.065,.141),(72,83,95),.014)
                g.prism([(.527,y+.011),(.784,y+.012),(.732,y+.111),(.711,y+.312),(.639,y+.416),(.611,y+.961),(.525,y+1.062)],-.011,.004,(63,71,83))
                g.box((.778,y+.628,.005),(.149,.384,.044),(27,34,45),.008)
                g.box((.825,y+.634,.027),(.096,.298,.022),(17,26,38),.004)
                g.box((.559,y+.531,.023),(.046,.764,.038),(74,85,98),.014)
            g.box((.886,.574,-.079),(.281,.294,.214),(54,65,76),.031)
            g.prism([(.312,.381),(.352,.351),(.438,.489),(.737,.629),(.716,.714),(.443,.682),(.331,.543)],-.056,.031,(61,68,78))
    g.finish()
    set_env(col,m['glow'],'门口 • Refraction',[((-.54,2.184,1.535),1.491,(27,36,42),(1.137,.956,.849)),((-.397,-2.29,.261),1.844,(21,27,35),(1.134,.548,1.308))])
def sculpt_curve(g):
    bend0=11.452
    bend1=2*((DECK-FLOOR)/SLOPE-bend0)+bend0
    def bend(x,y,z):
        if y<=bend0:return x,y,z
        delta= min(y,bend1)-bend0
        return (x,y,z-SLOPE*delta*delta*.5/(bend1-bend0)-max(0.,y-bend1)*SLOPE)
    g.P=[bend(*p) for p in g.P]
def ribbon(g,a,b,side,c):
    with g.at(scale=(side,1,1)):
        mid=.5*(a+b);l=b-a
        g.box((.447,mid,-.075),(.182,l-.001,.176),(25,32,43),.012)
        g.box((.447,mid,-.008),(.099,l-.001,.088),(37,32,29),.005)
        g.box((.452,mid,.026),(.067,l-.013,.026),(78,61,46),.004)
        g.box((.428,mid,.041),(.006,l-.036,.006),(99,77,56),.002)
        g.box((.481,mid,.03),(.011,l-.021,.029),(58,45,38),.002)
        g.box((.391,mid,.0),(.041,l-.018,.057),(32,44,56),.004)
        g.box((.539,mid,-.027),(.071,l-.026,.117),(44,52,63),.006)
        g.box((.727,mid,-.052),(.404,l-.016,.16),c,.018,tint(c,1.18))
        g.box((.881,mid,-.034),(.053,l-.035,.121),tint(c,1.121),.009)
        if l>.53:
            g.prism([(.534,a+.114),(.694,a+.074),(.779,a+.091),(.829,b-.249),(.883,b-.087),(.571,b-.109)],.018,.031,tint(c,.882))
            g.beam((.627,a+.142,.033),(.749,b-.147,.034),.013,.012,tint(c,.853))
    return g
def upper_run(col,m):
    from millwork import upper_panel
    g=Geo(col,m['gallery'],'归途 • Engraved ascending roadway')
    a=atan(SLOPE)
    length=(14.158-Y0)/cos(a)
    with g.at((X,Y0,FLOOR+SLOPE*Y0),a,axis='X'):
        for i in range(13):
            g.part('折返廊 • 坡面砖 %02d'%(i+1))
            k=length*i/13;l=length*(i+1)/13
            deck_panel(g,-.376,.376,k,l,.009,(69,71,79) if i%2 else (67,70,75),i,1)
            for side in [1,-1]:
                ribbon(g,k,l,side,(42,51,63))
                upper_panel(g,k,l,side,i)
                g.box((1.611*side,.5*(k+l),-.189),(1.388,l-k+.001,.296),(29,38,49),.012)
                g.box((1.091*side,.5*(k+l),-.053),(.37,l-k-.012,.094),(45,51,58),.007)
                g.box((1.318*side,.5*(k+l),-.049),(.033,l-k+.005,.104),(51,61,73),.003)
                g.box((.995*side,.5*(l+k),-.271),(.311,l-k,.436),(24,31,44),.031)
            g.box((0,.5*(k+l),-.297),(1.938,l-k+.003,.376),(32,42,53),.038)
    sculpt_curve(g)
    g.finish()
    h=Geo(col,m['gallery'],'廊腰 • The ramparts')
    # Bridge flanges continue past the top into the nave
    with h.at((X,0,DECK)):
        h.box((0,15.655,-.233),(2.019,3.737,.31),(34,40,52),.037)
        for k in range(3):
            lo=14.13+1.133*k
            deck_panel(h,-.446,.446,lo,lo+1.133,.014,(67,71,76),6+k)
            for sd in [-1,1]:
                with h.at(scale=(sd,1,1)):
                    h.box((.706,lo+.567,-.052),(.516,1.121,.127),(45,51,63),.015)
                    h.box((.795,lo+.567,.016),(.257,1.116,.052),(51,57,67),.009)
                    h.box((.507,lo+.567,.0),(.072,1.133,.069),(31,38,49),.006)
                    h.box((.671,lo+.567,.021),(.013,1.129,.02),(32,43,51))
        h.box((0,14.157,-.042),(2.021,.127,.139),(56,61,71),.018)
        h.box((0,17.481,-.017),(1.91,.117,.112),(51,56,63),.014)
        for sd in [-1,1]:
            with h.at(scale=(sd,1,1)):
                h.box((1.133,14.73,-.483),(1.452,3.891,.857),(25,31,47),.034)
                h.box((1.337,14.86,-.108),(1.377,3.261,.121),(38,45,59),.012)
                h.box((1.424,14.636,-.058),(1.131,3.113,.047),(27,34,44),.007)
                h.box((1.057,15.121,-.038),(.257,2.566,.078),(37,46,53),.011)
                h.box((.946,16.863,-.185),(.489,.636,.289),(47,53,61),.007)
    h.finish()

def walls(col,m):
    g=Geo(col,m['gallery'],'通道 • Window recesses')
    with g.at((X,.0,0)):
        for sd in [-1,1]:
            with g.at(scale=(sd,1,1)):
                g.box((2.634,6.52,2.231),(.826,8.997,8.033),(15,21,33),.04)
                g.box((1.99,9.018,4.351),(.683,7.151,7.151),(18,26,34),.071)
                g.box((1.898,12.1,5.374),(.614,4.83,6.893),(24,31,35),.022)
                g.box((1.506,12.719,5.091),(.688,3.534,6.551),(17,23,32),.046)
                g.box((1.409,14.442,5.37),(.78,.321,6.922),(28,34,44),.023)
                for i,(x,y,zz,w,c) in enumerate([(2.361,4.784,-.439,3.173,(19,28,39)),(1.875,7.445,1.272,2.487,(12,18,23)),(1.467,10.23,2.266,3.214,(12,17,21)),(1.26,13.3,3.223,2.054,(28,34,41))]):
                    with g.at((x,y,zz),-pi*.5):
                        g.box((0,.286,2.33),(w,.494,5.87),c,.038)
                        g.box((0,.074,2.289),(w-.21,.176,5.319),tint(c,1.143),.031)
                        base=[(-.391,.841),(-.191,.457),(0,.388),(.212,.465),(.404,.798),(.424,4.871),(.347,5.151),(-.333,5.106),(-.431,4.887)]
                        poly=[(k*w*.844,z) for k,z in base]
                        g.panel(poly,.001,-.157,tint(c,1.682),'Y',.087,tint(c,1.092))
                        g.panel(shrink(poly,.061),-.137,-.204,tint(c,.842),'Y',.031,tint(c,2.022))
                        g.prism(shrink(poly,.104),-.211,-.218,tint(c,.793),'Y')
                        g.box((0,-.225,2.711),(.107,.062,3.167),tint(c,.881),.007)
                        for sign in [-1,1]:
                            g.box((w*.451*sign,-.085,2.321),(.162,.335,6.014),tint(c,1.426),.028)
                            g.box((w*.42*sign,-.194,2.56),(.048,.184,5.461),tint(c,1.737),.009)
                            g.box((w*.492*sign,-.121,2.57),(.024,.235,5.777),tint(c,2.),.006)
                            g.box((w*.422*sign,-.134,.616),(.247,.339,.627),tint(c,1.374),.058)
                        g.box((0,.014,.093),(w,.272,.27),tint(c,1.614),.034)
                        if i==3:
                            g.box((1.007,-.174,2.086),(.433,.414,6.181),(41,48,53),.043)
                            g.box((.753,-.393,2.897),(.135,.173,5.514),(48,55,63),.019)
                # Coping accents flanking the lit floor
                with g.at((0,Y0,FLOOR+SLOPE*Y0),atan(SLOPE),axis='X'):
                    for i in range(11):
                        y=1.113+i*1.167
                        x=1.608 if i<6 else 1.245 if i<9 else .81
                        g.box((x,y,-.021),(.47,1.173,.256),(27,36,48),.042)
                        g.box((x-.17,y,.073),(.034,1.174,.077),(32,41,51),.014)
                g.box((.949,13.433,3.477),(.597,2.031,.323),(33,41,54),.056)
                g.box((.876,13.432,3.64),(.461,2.019,.084),(53,55,61),.017)
                g.box((.848,13.678,3.683),(.422,1.52,.057),(42,47,57),.009)
                g.box((.69,13.552,3.703),(.037,1.759,.043),(68,62,57),.007)
                g.box((1.874,12.75,3.226),(1.577,3.662,.457),(23,31,43),.016)
        with g.at((0.,Y0,2.41),atan(SLOPE),axis='X'):
            g.box((0,8.873,.876),(5.55,13.819,.486),(15,21,31),.011)
            for sd in [-1,1]:
                g.box((1.367*sd,8.673,.513),(.517,12.571,.385),(22,32,42),.047)
                g.box((.956*sd,8.671,.586),(.122,12.471,.363),(31,41,47),.026)
            for y in [4.87,7.26,9.64,11.99]:
                g.box((0,y,.583),(4.211,.291,.257),(18,27,41),.047)
        g.box((0,13.856,8.254),(4.83,3.223,.469),(31,34,41))
        g.box((0,15.092,7.864),(4.16,.571,.309),(23,28,31),.028)
        g.box((0,15.284,7.766),(.717,.573,.314),(24,38,42),.047)
    g.finish()
    ceiling_lens(col,m,(-.294,15.294,7.611),'长庑 • Crown',.094)

def traffic(col,m,drones):
    for kw in json.loads((SRC/'cargo_g.json').read_text('utf8')):
        if 139.12<kw['span'][0]<139.15:kw['span'][0]=137.8
        ob=drones.add(col,**kw)
        linear(ob)
def build_turn(parent,m,cam,drones):
    path,B=gallery_coords()
    camera_segment(cam,path[(path[:,0]>138.5001)&(path[:,0]<=149.)],B,DS,180)
    root=field_root(parent,'中心 • 归航坐标系',B,180,DS)
    m.update(gallery=gallery_stone())
    elbow(coll('09.1  石拱 • Vestibule',parent),m)
    upper_run(coll('09.2  坡道 • Raked gallery',parent),m)
    walls(coll('09.3  高窗 • Recesses',parent),m)
    traffic(coll('09.4  归航 • Cargo',parent),m,drones)
    sparks=coll('09.5  尘雾 • Motes',parent)
    long_dust(sparks,m,'折光',[
        ((-1.376,1.077,-.126),(.127,-.998,.034),.189,42,.026),
        ((-1.21,3.026,.213),(-.04,2.871,1.11),.446,72,.032),
        ((.88,8.183,2.774),(.131,4.721,2.616),.541,138,.028),
        ((-.374,12.141,4.593),(.116,7.124,2.233),.65,109,.031)],442)
    streaks(sparks,m,path,[
        (140.221,443,417,448,211,1.28,3.141,.083,(134,208,240)),
        (142.314,491,39,394,69,1.394,2.062,.088,(143,194,242)),
        (143.44,344,711,212,724,1.386,2.196,.145,(234,205,109)),
        (144.974,680,752,665,682,1.261,1.961,.086,(223,199,92)),
        (145.348,467,723,137,877,2.064,2.2,.123,(121,206,252)),
        (145.942,427,613,357,676,1.419,1.791,.141,(129,238,247)),
        (147.552,742,112,703,123,1.343,1.637,.14,(91,230,238))])
    from ignition import bursts
    bursts(coll('09.6  金焰 • Two impacts',parent),m,path)
    adopt(parent,root);visible_group(parent,124.76,151.83)

