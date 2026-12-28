"""Close approach of the cargo automata in the western passage.
The black glass fittings use a four-sided pivot lock. All sizes are crate widths.
"""
from core import *
from mathutils import Matrix, Vector

def wear(g,l,red,base,br,top,iron,bronze):
    # Pressed frame with a thin ridge along the sill and a folded shadow under the lid
    dark=(55,19,17) if red else (12,12,18)
    light=(114,57,38) if red else (55,46,41)
    seam=(26,15,19) if red else (7,9,14)
    g.prism([(-.353,.278),(-.257,.153),(-.204,.112),(-.124,-.131),(-.071,-.177),(0,-.19),(.071,-.177),(.124,-.131),(.204,.112),(.257,.153),(.353,.278)],-.4827,-.4859,base,'Y')
    g.prism([(-.194,.231),(0,.288),(.194,.231),(.129,-.052),(.122,-.262),(.064,-.239),(0,-.196),(-.064,-.239),(-.122,-.262),(-.129,-.052)],-.49,-.496,seam,'Y')
    for z,b,w,h,col in [(-.406,-.499,.998,.024,dark),(-.322,-.501,.998,.022,light),(-.281,-.493,.935,.021,base),(.278,-.5,.954,.019,dark),(.286,-.498,.987,.009,bronze),(.31,-.512,.942,.006,iron),(.398,-.51,.928,.011,top)]:
        g.box((0,b,z),(w,.011,h),col,.0021)
    # Deep tapered setting for a small pyrite lozenge
    plate=[(-.148,.267),(-.114,.35),(-.045,.388),(0,.395),(.045,.388),(.114,.35),(.148,.267),(.069,.134),(.025,.009),(-.025,.009),(-.069,.134)]
    g.prism(plate,-.495,-.513,seam,'Y',end=shrink(plate,.057))
    g.prism(shrink(plate,.104),-.512,-.522,dark,'Y',end=shrink(plate,.172))
    main=[(-.113,.283),(-.056,.354),(0,.38),(.056,.354),(.113,.283),(.048,.167),(.022,.067),(-.022,.067),(-.048,.167)]
    g.prism(main,-.523,-.529,base,'Y',end=shrink(main,.051))
    g.prism([(-.022,.133),(.022,.133),(.017,-.006),(-.017,-.006)],-.519,-.53,dark,'Y')
    g.prism([(0,.375),(.059,.302),(0,.203),(-.059,.302)],-.514,-.536,light,'Y',end=[(0,.372),(.052,.302),(0,.21),(-.052,.302)])
    for side in (-1,1):
        with g.at(scale=(side,1,1)),l.at(scale=(side,1,1)):
            # Fluted bridge of the turning key, the upper end is cut into the clasp.
            g.prism([(.067,.056),(.129,.157),(.169,.112),(.176,-.239),(.145,-.268),(.102,-.268),(.098,-.047),(.063,-.016)],-.495,-.507,dark,'Y')
            g.prism([(.173,.084),(.203,.072),(.319,.224),(.253,.126),(.198,.055),(.185,-.041),(.175,-.058)],-.4838,-.487,tint(base,1.061),'Y')
            g.prism([(.239,.209),(.276,.164),(.378,.111),(.392,.146),(.293,.186),(.238,.237)],-.484,-.491,br,'Y')
            g.prism([(.303,.056),(.332,.121),(.468,.121),(.468,-.068),(.339,-.068)],-.503,-.511,dark,'Y')
            g.prism([(.319,.056),(.343,.103),(.456,.103),(.456,-.05),(.351,-.05)],-.511,-.5117,base,'Y')
            # Sloped facets set off the two mirrored hooks
            l.prism([(.323,.074),(.338,.092),(.352,.084),(.348,.038)],-.5158,-.5163,(172,167,142),'Y')
            l.prism([(.351,.076),(.35,.066),(.348,.039),(.344,.058)],-.5165,-.5168,(97,113,127),'Y')
            l.prism([(.338,.092),(.458,.092),(.458,.089),(.349,.085)],-.5157,-.5161,(191,187,177),'Y')
            l.prism([(.373,.024),(.399,-.004),(.405,-.015),(.39,-.022)],-.5151,-.5159,(103,112,127),'Y')
            for v in (-1,1):
                z=v*.298
                g.box((.449,-.496,z),(.057,.031,.031),dark,.007,br)
                g.box((.478,-.479,z+v*.022),(.041,.062,.051),br,.008,light)
                g.cyl((.477,-.512,z+v*.023),.011,.008,dark,10,axis='Y')
                g.cyl((.477,-.516,z+v*.023),.007,.006,light,6,axis='Y')
            g.box((.463,-.46,.017),(.041,.052,.522),dark,.009,light)
            g.box((.449,-.484,.0),(.009,.008,.522),br,.002)
            g.box((.446,-.507,.015),(.026,.013,.176),dark,.004)
            g.box((.458,-.511,.019),(.006,.011,.165),light,.002)
            for z in (-.247,.252):g.box((.456,-.495,z),(.037,.045,.061),dark,.008,br)
            # Black flush rivets, each drilled through a brass bushing
            for x in (.394,.454):
                g.cyl((x,-.5104,.352),.0137,.0035,dark,12,axis='Y')
                g.cyl((x,-.5126,.352),.0086,.0028,light,8,axis='Y')
                g.box((x,-.5143,.352),(.0091,.0029,.0022),seam)
            g.prism([(.398,-.264),(.406,-.239),(.382,-.218),(.346,-.218),(.316,-.244),(.214,-.264)],-.483,-.491,dark,'Y')
            g.beam((.471,-.497,-.395),(.471,-.498,-.339),.011,.015,dark,.003)

def deck(g,l,red):
    basalt=(15,17,23) if not red else (57,21,19)
    rim=(40,40,47) if not red else (82,35,27)
    felt=(22,21,29) if not red else (45,16,21)
    g.cyl((0,0,.432),.344,.014,felt,48)
    for i in range(8):
        a=i*pi/4
        with g.at(a=a),l.at(a=a):
            g.ring((0,0,.443),.353,.033,.01,basalt,11,.019,.758)
            g.ring((0,0,.448),.352,.005,.006,rim,10,.052,.736)
            g.ring((0,0,.441),.171,.014,.008,rim,12,.04,.736)
            g.prism([(.191,-.004),(.233,-.009),(.323,-.005),(.324,.005),(.232,.009),(.191,.004)],.438,.445,basalt)
            g.box((.397,0,.439),(.043,.024,.015),felt,.003,rim)
            g.box((.397,0,.446),(.019,.019,.012),rim,.002)
            if i%2:
                g.box((.559,0,.428),(.078,.025,.015),basalt,.003)
                g.cyl((.568,0,.436),.017,.006,rim,8)
                g.cyl((.568,0,.44),.009,.004,basalt,6)
    g.cyl((0,0,.44),.145,.013,(31,30,35),36)
    g.ring((0,0,.446),.128,.009,.009,rim,36)
    g.ring((0,0,.45),.112,.004,.004,basalt,36)

def crown(g,l,h):
    # Interrupted brass crown and its pinched black equator
    shade=(10,23,32);steel=(29,37,43);blue=(26,48,68);bronze=(104,81,53)
    for j in range(4):
        with g.at(a=pi*.5*j),l.at(a=pi*.5*j):
            g.arc((0,0,1.47),[(.16,-.022),(.185,-.03),(.194,-.023),(.199,.012),(.188,.029),(.161,.026)],shade,11,.041,1.532)
            g.ring((0,0,1.492),.19,.012,.008,steel,11,.043,1.523)
            g.prism([(.162,1.476),(.173,1.491),(.184,1.516),(.201,1.527),(.215,1.508),(.22,1.471),(.196,1.444),(.174,1.441)],-.021,.014,shade,'Y')
            g.box((.19,.031,1.468),(.049,.031,.037),steel,.008)
            # Circular brace of the lower lifting ring, fine gold and cool glass slits
            g.arc((0,0,1.031),[(.123,-.022),(.176,-.028),(.192,-.006),(.174,.019),(.16,.026),(.123,.024)],shade,14,.061,1.514)
            g.arc((0,0,1.001),[(.151,-.028),(.201,-.025),(.217,-.012),(.203,.016),(.18,.023)],steel,12,.04,1.43)
            g.ring((0,0,1.002),.211,.013,.014,shade,12,.08,1.42)
            l.ring((0,0,.989),.216,.0083,.008,(91,207,237),11,.11,1.354)
            l.ring((0,0,.986),.217,.005,.004,(208,229,207),9,.326,1.181)
            l.ring((0,0,1.047),.189,.007,.011,(209,218,167),11,.116,.77)
            l.ring((0,0,1.048),.189,.007,.013,(133,208,235),7,.789,1.191)
            g.prism([(.161,.989),(.192,.988),(.207,1.021),(.199,1.038),(.184,1.052),(.141,1.063)],-.023,.029,shade,'Y')
            g.cyl((.163,0,1.07),.021,.029,steel,9,.018)
            g.cyl((.163,0,1.083),.011,.006,bronze,9,.008)
    with g.at((0,0,1.467),pi*.5,axis='X'):
        for k in range(2):
            g.ring((0,0,0),.175,.021,.088,steel,13,pi+(k*.5+.013)*pi,pi+(k*.5+.482)*pi)
            g.ring((0,0,0),.181,.013,.091,shade,14,pi+(k*.5+.031)*pi,pi+(k*.5+.449)*pi)
    # Egret-shaped insulated shoulders and ceramic overhangs
    for j in range(4):
        with g.at(a=j*pi*.5+.156),l.at(a=j*pi*.5+.156),h.at(a=j*pi*.5+.156):
            g.prism([(.201,1.394),(.237,1.423),(.282,1.408),(.318,1.371),(.319,1.343),(.294,1.335),(.274,1.322),(.24,1.326),(.22,1.344)],-.053,.055,shade,'Y')
            g.prism([(.199,1.382),(.237,1.403),(.291,1.381),(.318,1.356),(.317,1.333),(.274,1.331),(.233,1.303),(.219,1.337)],-.058,-.043,steel,'Y')
            g.prism([(.219,1.387),(.231,1.411),(.249,1.419),(.264,1.433),(.293,1.423),(.301,1.408),(.268,1.414)],-.008,.021,steel,'Y')
            g.box((.263,-.05,1.373),(.041,.023,.032),blue,.006,steel)
            g.cyl((.246,-.062,1.371),.012,.009,bronze,9,axis='Y')
            g.cyl((.262,0,1.329),.046,.03,steel,11,.037)
            g.cyl((.262,0,1.318),.04,.017,blue,11,.033)
            l.cyl((.262,0,1.308),.029,.009,(98,192,208),11,.021)
            l.rod((.297,0,1.399),(.354,0,1.473),.008,(158,212,213),.0004,7)
            l.rod((.298,0,1.399),(.329,0,1.43),.009,(220,222,140),.0005,6)
            with h.at((.194,-.012,1.207),.467,axis='Y'):
                h.orb((0,0,0),.061,(38,119,152),9,6,(.61,.63,2.143))
                h.orb((0,0,.043),.049,(46,66,31),10,6,(.61,.75,1.45))
    # Pin hovering within the open armature. The material is kept distinct from the shell.
    l.cyl((0,-.163,1.184),.014,.085,(45,176,236),7,.025)
    l.cyl((0,-.163,1.12),.001,.066,(24,129,215),6,.013)
    for sig in [-1,1]:
        with l.at(scale=(sig,1,1)):
            l.prism([(.002,1.224),(.013,1.224),(.034,1.248),(.047,1.246),(.025,1.211),(.013,1.201)],-.165,-.179,(242,239,148),'Y')
            l.rod((.012,-.163,1.188),(.029,-.163,1.104),.009,(57,134,212),.0009,6)
    # A glazed seam on the lens and two tiny chromatic highlights
    l.path([(-.065,-.08,1.657),(-.037,-.081,1.684),(-.004,-.081,1.697),(.017,-.082,1.697),(.032,-.081,1.682),(.038,-.087,1.644),(.056,-.129,1.588)],.0037,(255,240,153),6)
    l.rod((.046,-.131,1.587),(.052,-.159,1.531),.005,(96,211,242),.0009,7)
    for d in [-1,1]:
        with l.at(scale=(d,1,1)):
            l.path([(.044,-.16,1.436),(.041,-.155,1.411),(.038,-.145,1.387),(.034,-.127,1.356)],.0033,(142,231,244),6)
    for d in [-1,1]:
        with h.at((d*.226,-.071,.722),-d*.304,axis='Y'):
            h.orb((0,0,0),.132,(38,164,217),14,8,(.73,.761,2.384))
            h.orb((0,0,0),.109,(69,154,206),12,8,(.53,.41,2.26))
        with h.at((d*.309,-.025,.438)):
            h.orb((0,0,0),.137,(18,74,141),11,7,(.57,.53,.84))


def obsidian(s,c,u,v,w,d,nz):
    floor=s.smooth(w,.348,.44)
    az=s.smooth(w,.402,.51)
    ax=s.abs(u);ay=s.abs(v)
    # The front is nearly in silhouette. A copper backlight grazes the hinge faces.
    front1=s.mul(s.smooth(w,.411,.272),s.smooth(w,-.424,-.326),s.smooth(s.abs(nz),.7,.13))
    red=s.smooth(s.split(s.pigment())[0],58,105)
    back=s.mul(s.smooth(d,4.61,.76),s.smooth(ay,.493,.203),s.smooth(ax,.433,.516))
    enamel=s.mix((.428,.502,.593),(.845,.664,.586),red)
    enamel=s.addv(enamel,s.scale((.337,.353,.376),s.smooth(d,4.2,22)))
    dark=s.mult(c,enamel)
    dark=s.mult(dark,s.mix((1,1,1),(.799,.861,.971),s.mul(front1,s.smooth(d,8.,1.6))))
    roll=s.pow(s.inv(s.facing()),3.76)
    hoop=s.gauss(w,.063,.445)
    dark=s.addv(dark,s.scale((41,23,14),s.mul(roll,hoop,s.smooth(d,9.34,1.44))),
            s.scale((62,29,13),s.mul(back,s.gauss(ay,.429,.09),s.smooth(s.abs(nz),.91,.12))))
    atten=s.anim('Ward light',[(2,.2),(67,.41),(69,.614),(70,.789),(71,.93),(72.94,1),(73.66,.893),(74.5,.43),(75.27,.14),(77.89,.87),(79.41,.472),(83.882,.854),(86,.75)])
    glow=s.mul(atten,s.gauss(w,.432,.118),s.smooth(ay,.61,.1),s.gauss(ax,.29,.087))
    dark=s.addv(dark,s.scale((6,32,57),s.mul(floor,s.gauss(ax,.261,.143),s.gauss(w,.44,.104))),
               s.scale((8,38,77),glow))
    crown=s.mult(c,(.847,1.07,1.211))
    crown=s.addv(crown,s.scale((4,23,34),s.mul(s.gauss(w,1.309,.32),roll)))
    out=s.mix(dark,crown,az)
    # Etching left by the stamps crossing the black surface. Subpixel grain is damped at range.
    grain=s.noise(s.mult(s.source('ShaderNodeTexCoord','Object'),(4.817,4.112,10.7)),4.2,3,.72,.046)
    return s.scale(out,s.add(1,s.mul(.185,s.sub(grain,.5),s.smooth(d,3.279,.88))))

def flux(s,gain,color,t,theta,z,f,inner,q,u,v):
    # Symmetric wave bands in the lens. Bright lobes move around a clear centre.
    a=s.add(s.mul(2.,theta),s.mul(.158,t),s.mul(z,4.68))
    b=s.add(s.mul(4.,theta),s.mul(-.218,t),s.mul(z,-2.734))
    band=s.pow(s.fac(s.m('COSINE',a),.5,1),4.77)
    arc=s.pow(s.fac(s.m('COSINE',b),.5,1),12.4)
    ray=s.mul(s.smooth(z,.419,.521),s.smooth(z,1.067,.837))
    f1=s.pow(s.inv(f),1.19)
    fringe=s.smooth(f,.79,.055)
    line=s.mul(s.pow(s.inv(f),3.88),s.add(s.mul(.617,q),s.mul(.69,band)))
    solid=s.mul(s.smooth(s.abs(u),.047,.116),s.pow(f,1.17))
    spill=s.mul(s.add(.35,s.mul(line,.8)),s.smooth(z,.541,.431))
    k=s.add(s.mul(.031,gain),s.mul(.173,band,fringe),s.mul(.131,arc),s.mul(.072,solid,inner),
        s.mul(.067,f1),s.mul(line,.42))
    light=s.add(s.mul(k,ray),s.mul(.188,spill))
    color=s.mix(color,(71,204,246),.717)
    color=s.mix(color,(235,229,157),s.mul(.732,arc,band))
    return color,s.mul(light,s.inv(s.source('ShaderNodeNewGeometry','Backfacing')))

def cornea(s,c,u,v,z,f):
    # Eye shifts from clear turquoise to a yellow cap above a black equatorial band
    t=s.anim('Glass refraction',[(2,0),(164,137)])
    grain=s.noise(s.xyz(s.mul(u,36),s.mul(v,30),s.add(s.mul(z,27),s.mul(.7,t))),1.67,2,.531,.423)
    g=s.add(z,s.mul(u,.28),s.mul(v,.136))
    cool=s.mix((5,91,171),(46,194,250),s.add(s.mul(.43,s.smooth(v,.12,-.14)),s.mul(.381,grain)))
    shell=s.mix(cool,(246,232,129),s.smooth(g,1.462,1.529))
    shell=s.addv(shell,s.scale((33,47,61),s.pow(s.inv(f),2.21)),s.scale((29,23,16),s.gauss(z,1.55,.072)))
    shell=s.addv(shell,s.scale((23,51,89),s.mul(s.gauss(z,1.38,.086),s.gauss(u,.056,.039))))
    streak=s.gauss(s.add(u,s.mul(.39,v)),0,.0097)
    return s.addv(shell,s.scale((49,63,53),s.mul(streak,s.smooth(v,-.07,-.084))))

