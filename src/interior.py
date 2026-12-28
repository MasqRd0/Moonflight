"""The furnace • corrugated climb, copper cooling ducts and sentry cells."""
from utility import *
from vaults import camera_segment,chasm_coords,CS
from effects import scanner,dust
DCS=.282
DS=CS*DCS
def furnace_coords():
    C,B=chasm_coords()
    P=clip_path(['path_d.csv'])
    A=B+np.array([-C[-1,2],C[-1,1],C[-1,3]])*CS
    return P,A-DS*P[0,1:4]
def ramp_shader():
    s=Shader('烧结铜 • Rust, gold leaf and firelight')
    pos=s.source('ShaderNodeTexCoord','Object'); x,y,z=s.split(pos);d=s.mul(s.dist(),1/DS)
    nx,ny,nz=s.split(s.norm())
    c=mineral(s,s.pigment(),1.06,2.8)
    work=s.noise(s.mult(pos,(2.7,.93,1.27)),15.,3,.67,1.41)
    chip=s.pow(s.smooth(work,.4,.93),2.)
    nick=s.add(.81,s.mul(.33,work),s.mul(.16,chip))
    # Direction and occlusion. Upper plates receive raking illumination from the service slot.
    sun=s.add(.577,s.mul(.434,s.m('MAXIMUM',nz,0)),s.mul(.215,s.m('MAXIMUM',nx,0)),s.mul(.086,s.m('MAXIMUM',ny,0)))
    gr=s.pow(s.inv(s.facing()),4.1)
    gold=s.smooth(y,.99,-4.27)
    far=s.smooth(y,16.2,22.09)
    pedestal=s.smooth(z,.14,1.81)
    skylight=s.mul(s.smooth(x,-2.82,1.87),s.smooth(y,-1.9,3.24))
    k=s.add(.38,s.mul(.39,skylight),s.mul(.219,gold))
    c=s.scale(c,s.mul(sun,nick,k))
    c=s.addv(c,s.scale((21,16,12),s.mul(gr,s.smooth(x,-2.,1.7))))
    # Hot walls along the inclined section and a softer bronze wash at the exit
    amber=s.mul(s.smooth(y,2.41,-1.86),s.gauss(x,0,4.65),s.gauss(z,-1.21,4.69))
    c=s.mix(c,s.mult(c,(1.13,.723,.697)),amber)
    c=s.addv(c,s.scale((48,18.5,15),s.mul(amber,s.add(.71,s.mul(.19,nz),s.mul(.28,work)))))
    spill=s.mul(s.gauss(x,2.1,.802),s.gauss(y,-4.44,1.46),s.gauss(z,-.08,.931))
    c=s.addv(c,s.scale((82,32,17),spill))
    rim=s.mul(s.gauss(x,-2.411,.905),s.gauss(y,4.3,14.51),s.gauss(z,2.43,1.051))
    c=s.addv(c,s.scale((38,29,14),s.mul(.68,rim)))
    # Stripes of skylight across the wreckage, with a darker penumbra on one side
    t=s.add(y,s.mul(x,.681))
    pass1=s.mul(s.smooth(t,6.15,6.27),s.smooth(t,13.88,13.78))
    pass2=s.mul(s.smooth(t,14.54,14.63),s.smooth(t,18.77,18.62))
    pass3=s.mul(s.gauss(y,20.29,1.81),s.gauss(x,-.6,1.77))
    opening=s.mul(s.gauss(z,1.31,1.506),s.smooth(x,-2.65,-.66))
    skylight=s.mul(s.add(.131,s.mul(.714,pass1),s.mul(.756,pass2)),opening)
    c=s.addv(c,s.scale((35,28,22),s.mul(skylight,s.add(.26,s.mul(.92,s.ramp(nz,-.18,.76))),nick)))
    c=s.addv(c,s.scale((86,44,18),s.mul(pass3,nick,s.gauss(z,.75,.695))))
    c=s.addv(c,s.scale((34,35,34),s.mul(s.smooth(x,1.31,3.48),s.gauss(z,1.953,.373),s.smooth(y,1.1,6.9))))
    c=s.scale(c,s.lerp(.85,.96,s.smooth(d,2.1,8.35)))
    # End illumination: a pale rectangular opening disappears into warm backscatter.
    q=s.smooth(d,7.,21.6)
    k=s.add(.048,s.mul(q,.542),s.mul(.24,s.smooth(y,21.8,28.6)))
    f=s.mix((62,44,42),(164,151,143),s.mul(s.smooth(d,4.6,24.4),s.smooth(y,4,22.7)))
    c=s.mix(c,f,k)
    c=s.mix(c,(191,181,169),s.mul(.591,s.smooth(y,24.63,33.8),s.gauss(z,2.51,1.264)))
    # The overhanging machinery throws alternating wide shadows across the floor
    shade=s.add(.61,s.mul(.39,s.smooth(t,5.8,7.13)))
    shade=s.mul(shade,s.sub(1,s.mul(.44,s.smooth(t,9.3,9.42),s.smooth(t,12.904,12.735),s.smooth(z,2.7,1.3))))
    shade=s.mul(shade,s.sub(1,s.mul(.541,s.smooth(y,20.8,22.66),s.smooth(z,2.99,1.41))))
    shade=s.lerp(1,shade,s.smooth(y,-1.75,.8))
    c=s.scale(c,shade)
    c=s.scale(c,s.sub(1,s.mul(.43,s.gauss(z,2.382,.923),s.smooth(y,-2.,1.),s.smooth(x,-1.,-2.5))))
    c=s.mix(c,s.mult(c,(.81,.83,.79)),s.smooth(y,1.,-1.8))
    c=s.scale(c,s.sub(1,s.mul(.383,s.smooth(x,-.8,-2.1),s.smooth(y,-3.7,1.3))))
    c=s.scale(c,s.add(1.,s.mul(.164,s.gauss(x,-.96,1.211),s.gauss(y,18.9,2.231),s.gauss(z,.71,.39))))
    c=s.addv(c,s.scale((27,11,2),s.mul(pass3,s.gauss(z,.776,.247))))
    c=s.addv(c,s.scale((38,12,5),s.mul(s.gauss(y,-2.791,4.31),s.gauss(z,-1.4,3.19),s.smooth(x,2.21,-1.899),s.smooth(x,-2.91,-2.14))))
    c=s.addv(c,s.scale((36,15,9),s.mul(s.gauss(y,-1.34,2.42),s.gauss(z,.104,1.26),s.gauss(x,0,2.18))))
    c=s.scale(c,s.sub(1,s.mul(.36,s.smooth(x,.8,2.231),s.gauss(z,1.073,.726),s.gauss(y,9.14,7.72))))
    c=s.mix(c,(37,27,24),s.mul(.37,s.smooth(y,14.3,18.7),s.smooth(x,.93,2.133),s.smooth(y,26.3,24.28),s.smooth(z,1.891,.712)))
    c=s.addv(c,s.scale((37,16,4),s.mul(s.gauss(y,19.614,1.209),s.gauss(x,.31,1.354),s.gauss(z,.769,.099))))
    c=s.scale(c,s.sub(1.,s.mul(.47,s.gauss(z,2.09,1.),s.gauss(y,2.46,5.46),s.smooth(x,1.79,2.09))))
    k=s.mul(s.smooth(y,15.1,17.6),s.smooth(y,24.43,21.47),s.gauss(z,.753,.24))
    c=s.mult(c,s.mix((1,1,1),(.801,.734,.635),k))
    # Raised rails catch the low cut of daylight. The route alternates between warm and cool transverse shadows.
    rail=s.mul(s.gauss(z,.796,.227),s.gauss(x,-.767,1.168))
    pass4=s.mul(s.smooth(t,2.84,3.12),s.smooth(t,6.072,5.947))
    splay=s.mul(s.smooth(y,1.2,4.66),s.smooth(y,16.451,13.975))
    aperture=s.add(s.mul(.499,pass4),s.mul(.915,pass1),s.mul(.66,pass2))
    bounce=s.mul(splay,s.add(.192,s.mul(.7,aperture)),nick,s.smooth(z,1.897,.89))
    c=s.addv(c,s.scale((35,24,19),s.mul(rail,bounce)),s.scale((15,10,9),s.mul(bounce,s.smooth(x,1.038,-2.041))))
    c=s.addv(c,s.scale((18,12,9),s.mul(s.gauss(x,1.113,1.731),s.gauss(z,.797,.113),s.gauss(y,4.865,3.275))))
    c=s.addv(c,s.scale((24,22,17),s.mul(s.smooth(x,2.334,2.621),s.gauss(z,1.921,.179),s.gauss(y,8.,8.021))))
    c=s.addv(c,s.scale((88,41,16),s.mul(s.gauss(x,-.604,.348),s.gauss(z,.848,.236),s.gauss(y,9.731,1.569))))
    c=s.scale(c,s.sub(1,s.mul(.228,s.gauss(z,.776,.536),s.gauss(y,8.813,5.66),s.smooth(x,1.482,2.117))))
    c=s.addv(c,s.scale((71,49,32),s.mul(s.gauss(x,-.818,.946),s.gauss(z,.821,.24),s.smooth(t,10.1,10.127),s.smooth(t,12.174,12.139),nick)))
    c=s.scale(c,s.add(1.,s.mul(.74,s.gauss(z,.767,.142),s.gauss(x,-.917,.972),s.gauss(y,7.274,2.614),s.sub(work,.428))))
    c=s.addv(c,s.scale((28,14,4),s.mul(s.gauss(z,.748,.242),s.gauss(x,-.453,.331),s.gauss(y,14.371,1.27))))
    c=s.addv(c,s.scale((29,15,6),s.mul(s.gauss(x,-.649,.273),s.gauss(z,.821,.186),s.gauss(y,19.38,2.853))))
    c=s.addv(c,s.scale((8,12,17),s.mul(s.gauss(x,-2.383,.742),s.gauss(z,1.414,.908),s.gauss(y,16.5,4.933))))
    c=s.scale(c,s.sub(1,s.mul(.257,s.smooth(x,-.88,-1.921),s.gauss(z,.43,2.941),s.gauss(y,-5.211,5.432))))
    c=s.scale(c,s.sub(1,s.mul(.208,s.smooth(x,.983,2.667),s.gauss(z,.714,1.791),s.gauss(y,-3.112,2.544))))
    # Cut light along the last two rows of engraved floor plates.
    pass5=s.mul(s.smooth(y,22.383,24.115),s.smooth(y,30.91,27.4),s.smooth(z,2.344,1.319))
    fore=s.mul(s.gauss(y,19.471,2.141),s.gauss(z,.774,.327),s.smooth(x,.97,-.294))
    incise=s.mul(1.94,s.sub(work,.447),s.gauss(z,.746,.211))
    c=s.addv(c,s.scale((86,47,24),s.mul(pass5,s.add(.84,s.mul(.14,incise)),s.smooth(x,2.314,-.78))))
    c=s.addv(c,s.scale((17,14,7),s.mul(fore,s.add(.24,incise))))
    c=s.addv(c,s.scale((28,45,58),s.mul(s.gauss(x,-.29,.684),s.gauss(y,21.682,.764),s.gauss(z,.74,.082))))
    c=s.addv(c,s.scale((35,18,8),s.mul(s.gauss(x,2.209,1.231),s.gauss(y,24.191,1.421),s.gauss(z,1.666,.871))))
    c=s.scale(c,s.sub(1.,s.mul(.413,s.smooth(x,-1.134,-2.289),s.gauss(z,1.469,.911),s.gauss(y,5.669,4.568))))
    c=s.addv(c,s.scale((18,9,4),s.mul(s.gauss(y,.103,1.24),s.gauss(x,-1.721,.471),s.gauss(z,.969,.699))))
    # Cool raking reflections and luminous bronze along the leading edge.
    c=s.mix(c,s.mult(c,(.985,.871,.904)),s.mul(s.gauss(y,-2.478,4.769),s.smooth(z,.779,-.561)))
    c=s.addv(c,s.scale((16,6,5),s.mul(s.gauss(x,-2.1,.452),s.gauss(y,-2.47,2.492),s.gauss(z,.897,.832))))
    c=s.addv(c,s.scale((13,14,13),s.mul(s.gauss(x,-2.359,.734),s.gauss(z,1.474,.998),s.gauss(y,2.006,2.399))))
    c=s.addv(c,s.scale((14,16,17),s.mul(s.gauss(x,2.982,.891),s.gauss(z,1.882,.122),s.gauss(y,9.184,6.4))))
    c=s.addv(c,s.scale((31,13,2),s.mul(s.gauss(y,2.693,2.114),s.gauss(z,3.786,.317),s.gauss(x,-.521,.719),nick)))
    c=s.addv(c,s.scale((43,30,18),s.mul(s.gauss(y,24.621,2.119),s.gauss(z,1.302,.546),s.gauss(x,1.848,1.104),nick)))
    c=s.scale(c,s.sub(1.,s.mul(.52,s.gauss(y,22.786,1.294),s.gauss(z,.631,.569))))
    c=s.addv(c,s.scale((15,9,5),s.mul(s.gauss(y,3.672,2.241),s.gauss(z,.727,.177),s.gauss(x,-.26,.862))))
    c=s.addv(c,s.scale((16,10,8),s.mul(s.gauss(y,7.361,4.146),s.gauss(x,-2.81,.711),s.gauss(z,2.504,1.126))))
    c=s.mult(c,s.mix((1.,1.,1.),(.803,.737,.782),s.mul(s.gauss(y,17.744,3.991),s.gauss(z,.848,.347),s.smooth(x,-1.32,.15))))
    c=s.mult(c,s.mix((1.,1.,1.),(.799,.699,.713),s.mul(s.gauss(y,9.936,3.255),s.gauss(z,.799,.313),s.smooth(x,-.967,.41))))
    c=s.addv(c,s.scale((28,16,7),s.mul(s.gauss(y,-1.797,1.853),s.gauss(z,-.536,.991),s.gauss(x,0,1.056))))
    c=s.addv(c,s.scale((36,16,9),s.mul(s.gauss(y,9.113,2.971),s.gauss(z,.793,.154),s.gauss(x,-.613,.275))))
    c=s.addv(c,s.scale((15,18,13),s.mul(s.gauss(y,14.833,1.431),s.gauss(z,.88,.276),s.gauss(x,-.653,.756),s.smooth(nz,.222,.93))))
    return s.finish(c)
def duct_metal():
    s=Shader('通风口 • Copper spindle and vanes')
    x,y,z=s.split(s.source('ShaderNodeTexCoord','Object'))
    nx,ny,nz=s.split(s.norm())
    c=mineral(s,s.pigment(),.55,.72)
    c=s.scale(c,s.add(.69,s.mul(.14,nx),s.mul(.3,s.abs(nz)),s.mul(.26,s.abs(ny))))
    c=s.addv(c,s.scale((29,14,6),s.mul(s.gauss(z,2.526,.186),s.smooth(x,-3.41,-1.54))))
    c=s.mix(c,(138,98,75),s.mul(.213,s.smooth(s.dist(),17,67)))
    c=s.scale(c,s.add(.37,s.mul(.91,s.smooth(z,2.455,2.14)),s.mul(.51,s.smooth(z,2.61,3.31)),s.mul(.11,s.ramp(nx,.21,.42))))
    flank=s.mul(s.smooth(z,2.45,2.811),s.smooth(x,-3.293,-2.921))
    light=s.add(s.mul(.44,s.smooth(z,2.731,2.213)),s.mul(.94,flank))
    c=s.addv(c,s.scale((28,19,13),light))
    c=s.addv(c,s.scale((42,14,4),s.mul(s.gauss(z,2.52,.078),s.smooth(x,-2.591,-2.143))))
    tip=s.mul(s.smooth(x,-2.895,-2.215),s.gauss(z,2.638,.158))
    highlight=s.pow(s.smooth(s.abs(nz),.142,.96),3.21)
    c=s.addv(c,s.scale((49,19,5),s.mul(tip,highlight)),s.scale((18,11,9),s.mul(highlight,s.smooth(z,2.42,2.91))))
    c=s.scale(c,s.sub(1,s.mul(.38,s.gauss(z,2.568,.069))))
    c=s.scale(c,s.sub(1,s.mul(.36,s.smooth(y,8.771,11.146),s.smooth(y,19.361,16.814))))
    c=s.mult(c,(.891,.813,.785))
    c=s.addv(c,s.scale((46,19,5),s.mul(tip,s.gauss(z,2.666,.083),s.smooth(x,-3.011,-2.36),s.abs(nz))))
    warm=s.mul(s.smooth(x,-2.39,-3.216),s.gauss(z,2.006,.39))
    c=s.addv(c,s.scale((31,24,13),warm))
    c=s.scale(c,s.sub(1.,s.mul(.32,s.smooth(x,-2.671,-2.331))))
    r,_,_=s.split(s.pigment())
    # A low strip of reflected furnace light on the polished bronze caps.
    metal=s.mul(s.smooth(r,74.,145.),s.smooth(x,-2.926,-2.436))
    c=s.addv(c,s.scale((65,26,9),s.mul(metal,s.add(.32,s.mul(.72,s.gauss(z,2.646,.051))))))
    return s.finish(c)
def shader_glass():
    # A thin refractive-looking membrane, transparent at normal incidence.
    s=Shader('巡弋场 • Thin film, amber resonance')
    f=s.facing()
    p=s.source('ShaderNodeTexCoord','Object');x,y,z=s.split(p)
    t=s.anim('Flame drift',[(2,-80),(92,0),(114,28),(164,76)])
    fl=s.noise(s.addv(p,s.xyz(s.mul(.192,t),s.mul(-.34,t),s.mul(-.42,t))),2.23,2,.55,.48)
    mott=s.noise(s.addv(p,s.xyz(s.mul(.241,t),.029,s.mul(-.43,t))),6.06,3,.55,.65)
    finger=s.pow(s.smooth(fl,.362,.872),1.9)
    plume=s.pow(s.smooth(s.add(s.mul(.74,fl),s.mul(.26,mott)),.49,.77),1.94)
    # Interference ring strongest at the base and a moving crescent to one side
    base=s.pow(s.smooth(z,.21,-.985),2.5)
    dx,dy,dz=s.split(s.norm())
    th=s.m('ARCTAN2',dx,dz)
    a=s.add(s.mul(th,3),s.mul(.85,t))
    b=s.add(s.mul(th,5),s.mul(1.78,t))
    lobe=s.pow(s.fac(s.m('COSINE',a),.5,1),5.9)
    glint=s.pow(s.fac(s.m('COSINE',b),.5,1),18.65)
    distribution=s.add(.047,s.mul(base,.495),s.mul(lobe,.919),s.mul(.798,glint),s.mul(.481,plume))
    nu=s.add(.011,s.mul(.018,fl),s.mul(.056,finger),s.mul(.092,base))
    outline=s.add(s.mul(.181,s.pow(s.inv(f),1.82)),s.mul(.83,s.pow(s.inv(f),5.227)),s.mul(.711,s.pow(s.inv(f),22.69)))
    cloud=s.add(s.mul(.43,s.pow(s.inv(f),3.81),finger),s.mul(.21,s.pow(s.inv(f),1.82),plume))
    base1=s.mul(s.smooth(z,.26,-.988),s.pow(s.inv(f),2.771))
    distribution=s.add(distribution,s.mul(.364,base1),s.mul(.512,s.pow(s.fac(s.m('COSINE',s.add(s.mul(th,4.0),s.mul(.84,t))),.5,1),13.)))
    k=s.add(s.mul(outline,distribution),s.mul(cloud,s.add(.72,base)),s.mul(.059,nu))
    # A wandering specular crescent is stronger than the uniform Fresnel ring.
    phi=s.add(th,s.mul(t,.523),s.mul(s.source('ShaderNodeObjectInfo','Random'),5.834))
    patch=s.pow(s.fac(s.m('COSINE',phi),.5,1),5.32)
    gleam=s.mul(patch,s.pow(s.inv(f),2.604),s.smooth(z,.689,-.438))
    k=s.add(s.mul(k,s.add(.417,s.mul(.522,lobe),s.mul(.243,glint))),s.mul(2.27,gleam))
    c=s.mix((198,89,16),(427,273,83),s.sat(s.add(s.mul(.398,distribution),s.mul(.426,outline),s.mul(.463,plume))))
    c=s.mix(c,(394,294,136),s.sat(s.mul(gleam,2.116)))
    d=s.mul(s.dist(),.333)
    k=s.mul(k,s.add(.615,s.mul(.233,s.smooth(d,1.03,2.192)),s.mul(-.511,s.smooth(d,3.186,8.84)),s.mul(.09,finger)))
    c=s.mult(c,(.98,.952,.936))
    edge=s.sat(s.sub(1,s.mul(.06,nu)))
    front=s.inv(s.source('ShaderNodeNewGeometry','Backfacing'))
    fog=s.smooth(s.dist(),.32,2.71)
    active=s.mul(front,fog,s.source('ShaderNodeObjectInfo','Alpha'))
    return s.finish(c,s.mul(active,k),True,alpha=s.mul(active,.135,s.add(.61,s.mul(s.inv(f),1.24))))
def shader_splash():
    s=Shader('流焰 • Ember corona')
    p=s.source('ShaderNodeTexCoord','Object');x,y,z=s.split(p)
    t=s.anim('Current',[(2,-80),(92,0),(114,29),(164,76)])
    f=s.facing()
    plume=s.noise(s.addv(p,s.xyz(s.mul(-.16,t),s.mul(.019,t),s.mul(-.43,t))),4.9,3,.48,.88)
    cross=s.pow(s.smooth(plume,.49,.801),2.9)
    w=s.mul(s.gauss(f,.446,.183),cross)
    dot=s.mul(s.gauss(f,.245,.168),s.smooth(plume,.385,.758),s.smooth(z,.581,-.672))
    front=s.inv(s.source('ShaderNodeNewGeometry','Backfacing'))
    out=s.mul(front,s.add(s.mul(.296,w),s.mul(.059,dot)),s.smooth(s.dist(),.5,2.4),s.source('ShaderNodeObjectInfo','Alpha'))
    # A staggered stipple becomes individually resolvable on the closest fly-bys.
    nx,ny,nz=s.split(s.norm())
    a=s.m('ARCTAN2',nx,ny)
    v=s.m('ARCSINE',nz)
    angle1=s.mul(73.999,a);angle2=s.mul(73.42,v)
    u1=s.add(angle1,s.mul(.627,angle2))
    v1=s.sub(angle2,s.mul(.43,angle1))
    stipple=s.smooth(s.add(s.m('COSINE',u1),s.m('COSINE',v1)),.973,1.609)
    fly=s.mul(front,s.smooth(s.dist(),3.228,1.372),s.smooth(s.dist(),.047,.901),s.gauss(f,.328,.212),s.smooth(nx,.486,-.701))
    sparkle=s.anim('Grazing light',[(100.8,.013),(101.28,.61),(101.473,1.),(101.7,.14),(102.,.013),(104.97,.01),(105.24,.381),(105.34,.52),(105.48,0.),(109.11,.022),(109.45,.466),(109.621,.28),(109.91,.013)])
    fly=s.mul(fly,sparkle)
    halo=s.mul(fly,s.add(.087,s.mul(.201,stipple),s.mul(.14,s.gauss(f,.11,.091))))
    out=s.add(out,halo)
    return s.finish((231,158,63),out,True)
def amber_cell_lib(col,m):
    g=Geo(col,m['glass'],'辉光球 • Amber shell')
    g.orb((0,0,0),1,(242,174,72),96,52);g.finish(True)
    j=Geo(col,m['hazeD'],'外围流焰 • Corona');j.orb((0,0,0),1.18,(247,181,59),48,23);j.finish(True)
    g=Geo(col,m['lit'],'琥珀核 • Crystal core')
    h=Geo(col,m['glow'],'离子辉光 • Amber haze')
    a=Geo(col,m['lit'],'核心浮甲 • Gyro petals')
    g.orb((0,0,0),.033,(374,194,65),18,11,(.89,.89,1.19))
    g.torus((0,0,0),.0421,.003,(263,98,35),22,5)
    for i in range(4):
        with a.at(a=i*pi/2+.23):
            a.tapered([(.029,0,-.047,.014,.037,.003),(.047,0,-.013,.028,.038,.003),(.047,0,.02,.031,.039,.004),(.031,0,.046,.016,.03,.005)],(74,26,21))
            a.beam((.031,0,-.044),(.055,0,-.01),.004,.006,(162,54,28))
            a.cyl((.034,0,.041),.006,.018,(226,102,42),8,.002)
            g.rod((.047,-.017,0),(.047,.017,0),.0025,(245,91,17))
    h.orb((0,0,0),.221,(67,22,5),16,7);h.orb((0,0,0),.087,(198,77,14),16,7)
    g.finish(True);h.finish(True)
    obj=a.finish()
    for t in range(94,114,2):key(obj,'rotation_euler',t,(0,.05,(t-94)*1.2))
    linear(obj)
def cells(col,m,path):
    lib=bpy.data.collections.new('模型库 • 琥珀球');lib.use_fake_user=True
    amber_cell_lib(lib,m)
    data=json.loads((SRC/'furnace.json').read_text(encoding='utf-8'))
    for i,(name,p) in enumerate(list(data.items())[:22]):
        r=.51 if name[0]=='a' else .522
        if name[0]=='d':r=.545
        ob=root_empty(col,'浮游雷 %s • Amber %s'%(name.upper(),name.upper()),p,i*.937)
        ob.instance_type='COLLECTION';ob.instance_collection=lib
        ob.scale=(r,)*3
        show_for(ob,93.83 if name[0] in 'abc' else 96.1,{'a':102.46,'b':104.56,'c':106.46,'d':110.77,'e':112.6}[name[0]])
        # The sentries hang in a slowly moving field.
        for t in np.arange(94.,113.42,.5):
            phase=t*1.13+i*1.98
            key(ob,'location',t,(p[0]+.009*sin(phase),p[1]+.007*cos(phase),p[2]+.013*cos(phase)))
    # One shell breaks into hot fragments just beyond the right-hand side of the camera.
    spark_fan(col,m,path)
def spark_fan(col,m,path):
    r=random.Random(391)
    cen,q,f=pose_at(path,105.5)
    p=shot_point(path,105.5,1471,509,1.436)
    specs=[(.722,(201,62,8)),(.245,(412,129,18)),(.179,(619,342,71))]
    o=set_env(col,m['glow'],'引信 • Ignition',[(Vector((0,0,0)),rr,c,(1,1,1)) for rr,c in specs])
    for t,k in [(105.36,0),(105.417,.043),(105.45,.67),(105.5,1),(105.55,1),(105.6,.89),(105.696,.56),(105.757,0)]:
        key(o,'location',t,p)
        key(o,'scale',t,(k+.013,)*3)
        key(o,'color',t,(1,1,1,k))
    show_for(o,105.36,105.7667)
    # A fan of molten shapes overtakes the camera along the edge of the field.
    flare_white=set_env(col,m['glow'],'燃晕 • Backwash',[
        ((0,0,0),1.089,(196,24,12),(1.11,.84,1.35)),((-.04,-.121,.106),.568,(311,119,27),(1.461,.91,1.729)),((-.226,.002,-.121),.992,(124,29,11),(1.373,1.336,1.186))])
    for t,u,v,k in [(105.3917,1678,612,0),(105.45,1543,593,.34),(105.5,1377,408,.69),(105.61,1377,398,.914),(105.6667,1456,312,.914),(105.75,1956,70,.129),(105.792,2169,-27,0.)]:
        key(flare_white,'location',t,shot_point(path,t,u,v,1.02))
        key(flare_white,'scale',t,(.646,)*3)
        key(flare_white,'color',t,(1.,1.,1.,k))
    show_for(flare_white,105.3833,105.8)
    flare=Geo(col,m['lit'],'火花 • Burning plumes')
    for j in range(16):
        d=Vector((r.uniform(-.33,-.93),r.uniform(-.04,.41),r.uniform(.36,1.14)))
        a=r.uniform(.094,.213)
        with flare.at((0,0,0),mat=d.to_track_quat('Z','Y').to_matrix()):
            flare.orb((0,0,d.length*.172),.79,(421,127+6*j,11+j),20,12,(a*2.24,a*1.08,d.length*.863))
    plume=flare.finish(True)
    for t,u,v,sc in [(105.417,2013,1071,.02),(105.4667,1831,932,.51),(105.5,1748,777,1.012),(105.55,1570,617,1.131),(105.6,1582,508,1.28),(105.683,1593,513,1.356),(105.733,1986,115,.93),(105.77,2490,-265,.52)]:
        key(plume,'location',t,shot_point(path,t,u,v,1.34));key(plume,'scale',t,(sc,sc,sc))
    show_for(plume,105.417,105.783)
    for j in range(5):
        fire=Geo(col,m['add'],'火星 • Fire jets %02d'%(j+1))
        for i in range(7):
            angle=r.uniform(.12,1.91)+.89
            rr=r.uniform(.338,.79)
            pt=Vector([rr*cos(angle),r.uniform(.03,.464),rr*sin(angle)])
            width=r.uniform(.002,.008)
            c=r.choice([(543,267,53),(616,322,67),(307,102,19),(417,186,29)])
            fire.rod(pt*r.uniform(.02,.35),pt,width,c,.0004,7)
        ob=fire.finish()
        for dt,k,f in [(-.066,.013,0),(-.033,.437,.78),(0,1,1),(.033,1.364,.74),(.068,1.541,.12),(.099,1.798,.0)]:
            key(ob,'scale',105.487+dt+j*.009,(k,)*3)
            key(ob,'location',105.487+dt+j*.009,p)
            key(ob,'color',105.487+dt+j*.009,(1,1,1,f))
        show_for(ob,105.41,105.67)


def deck_panel(g,xstart,xend,y0,y1,h,c,seed,style=1):
    """Individually chamfered floor cassettes with broken scored lines and inlaid circles."""
    w=xend-xstart;l=y1-y0;b=min(.082,w*.14)
    x=(xstart+xend)*.5;y=(y0+y1)*.5
    with g.at((x,y,h)):
        g.box((0,0,-.091),(w-.01,l-.009,.141),tint(c,.53),.018)
        g.box((0,0,-.054),(w-.037,l-.027,.096),c,.015,tint(c,1.17))
        # drop-shouldered floating face
        a=w*.5-.032;z=l*.5-.021
        p=[(-a,-z+b),(-a*.719,-z*.941),(-a*.496,-z*.855),(a*.391,-z*.855),(a*.709,-z*.937),(a,-z+b),(a,z-.164),(a*.748,z-.08),(a*.486,z-.01),(-a*.503,z-.01),(-a*.77,z-.083),(-a,z-.17)]
        g.prism(p,-.031,.004,tint(c,.66))
        g.prism(shrink(p,.013),.004,.011,c)
        g.prism([(-a*.438,z),(-a*.421,z-.085),(-a*.184,z-.158),(-a*.076,z-.247),(a*.096,z-.247),(a*.224,z-.137),(a*.431,z-.064),(a*.477,z)],-.005,.003,tint(c,.89))
        if style:
            rr=min(w*.288,l*.31)
            for j in range(2):
                g.ring((0,-l*.028,.014+j*.003),rr*(1-.095*j),.0061,.004,tint(c,.702 if j==0 else .943),48,.023,6.245)
                g.ring((rr*.54,-rr*.766,.014+j*.003),rr*.931,.005,.005,tint(c,.661 if j==0 else .901),32,pi*.45,pi*1.13)
            g.ring((0,.047,.018),rr*.411,.005,.004,tint(c,.83),28,.43,6.17)
            g.prism([(-a*.451,z-.01),(-a*.431,z-.31),(-a*.08,z-.48),(.01,z-.423),(a*.226,z-.359),(a*.384,z-.279),(a*.432,z-.012)],.011,.021,tint(c,.89))
            g.prism([(.004,z-.504),(-a*.091,z-.756),(0,z-.714),(a*.071,z-.785)],.016,.026,tint(c,.929))
        else:
            g.ring((0,-l*.024,.014),min(w*.37,l*.33),.011,.012,tint(c,.864),31,.22,4.8)
            for j in [1,-1]:
                g.prism([(j*a*.996,z*.407),(j*a*.619,z*.251),(j*a*.491,z*.098),(j*a*.851,z*.292)],.012,.015,tint(c,.73))
        for j in (1,-1):
            with g.at(scale=(j,1,1)):
                g.prism([(a*.925,-z*.581),(a+.013,-z*.712),(a+.013,-z*.387),(a*.947,-z*.302)],.011,.028,tint(c,.69))
                g.prism([(a-.016,z*.655),(a+.014,z*.714),(a+.014,.416*z),(a-.024,.326*z)],.011,.027,tint(c,.78))
        if seed in (2,5,8,9,16):
            r=random.Random(seed)
            xx=a*r.uniform(-.8,.8);yy=z*r.uniform(-.38,.87)
            for k in range(7):
                xx1=xx+r.uniform(-.08,.135);yy1=yy-r.uniform(.058,.156)
                if abs(yy1)>z or abs(xx1)>a:break
                g.beam((xx,yy,.017),(xx1,yy1,.018),.006,.005,tint(c,.43));xx,yy=xx1,yy1
def channel(g,l,x,y1,y2,z,rad,bright):
    y=(y1+y2)*.5;w=y2-y1
    g.box((x,y,z-.021),(rad*4.88,w,.074),(47,32,29),.008)
    g.box((x,y,z+.018),(rad*3.34,w,.024),(157,86,41),.009)
    g.box((x,y,z+.034),(rad*1.91,w,.021),(207,113,49) if bright else (114,66,34),.006)
    if bright:l.box((x,y,z+.045),(rad*1.51,w,.012),(216,89,29),.004)
    for q in np.arange(y1+.193,y2-.032,.568):
        for sig in [-1,1]:
            g.prism([(x+sig*.018,q+.019),(x+sig*2.22*rad,q+.069),(x+sig*2.22*rad,q-.072),(x+sig*.018,q-.026)],z+.04,z+.061,(66,35,27))
        g.box((x,q,z+.051),(rad*2,.011,.011),(56,32,28))
def ascent(col,m):
    g=Geo(col,m['duct'],'登高 • Embossed inclined track')
    l=Geo(col,m['lit'],'橙光 • Longitudinal filaments')
    # Ramp rises from the low viaduct and joins the horizontal track.
    slope=.671
    u=.594
    with g.at((0,.172,u),atan(slope),axis='X'),l.at((0,.172,u),atan(slope),axis='X'):
        g.box((0,-6.987,-.351),(3.49,14.374,.612),(51,41,40),.027)
        for i in range(9):
            g.part('爬坡道 • 坡面板 %02d'%(i+1))
            a=-1.531*i-.017
            deck_panel(g,-.623,.623,a-1.523,a,.004,tint((135,105,92),.939+(i%3)*.036),i)
            for sign in [-1,1]:
                with g.at(scale=(sign,1,1)):
                    deck_panel(g,.716,1.489,a-1.522,a,.008,tint((126,94,80),.962+((i+sign)%3)*.035),i+3,0)
                    g.box((1.58,a-.766,.071),(.168,1.514,.212),(154,113,97),.022,(170,127,106))
                    g.box((1.732,a-.768,.021),(.15,1.508,.329),(87,65,54),.027,(119,87,77))
                    g.box((1.403,a-.768,.031),(.04,1.47,.058),(61,44,38),.012)
                    g.prism([(1.331,a-.317),(1.446,a-.281),(1.446,a-.718),(1.342,a-.875)],.014,.037,(85,69,64))
        g.part('爬坡道 • 侧轨总成')
        channel(g,l,.668,-13.69,-.041,.025,.021,True)
        channel(g,l,-.668,-13.69,-.041,.023,.019,False)
        l.box((-.668,-4.944,.069),(.025,9.808,.01),(166,65,32),.003)
        for sign in [-1,1]:
            with g.at(scale=(sign,1,1)):
                g.box((1.666,-6.882,-.111),(.092,13.7,.436),(85,58,48),.016)
                g.box((1.863,-6.882,-.378),(.236,13.7,.796),(72,51,42),.036)
                for j in [2,5,7]:
                    g.box((1.541,-1.533*j,.189),(.111,.536,.046),(47,34,34),.022)
                    g.box((1.555,-1.533*j,.217),(.118,.36,.025),(128,92,75),.011)
    g.part('爬坡道 • 墙体和基座')
    wall_index=len(g.P)
    g.box((0,-4.464,-7.896),(3.964,10.932,1.575),(49,39,38))
    for side in [1,-1]:
        with g.at(scale=(side,1,1)):
            if side==1:g.prism([(-10.372,-9.6),(-10.372,-7.36),(-6.427,-4.371),(-.039,-.306),(.544,-.325),(.582,-9.6)],1.56,1.975,(69,52,47),'X')
            g.box((2.151,-2.114,-5.85),(.413,4.371,10.622),(47,35,35),.036)
            g.box((2.3,-2.12,-.328),(.298,4.528,1.411),(78,57,49),.068)
            g.box((2.446,-2.04,.281),(.281,4.472,.428),(94,64,56),.053)
            if side==-1:
                g.box((2.684,-5.46,-3.491),(.18,2.6,7.17),(62,43,37),.03)
                g.box((2.577,-5.154,-1.39),(.277,3.04,1.986),(93,68,56),.049)
            if side==1:
                g.box((2.343,-8.03,-4.482),(.416,6.715,8.42),(67,55,52),.032)
                g.box((2.314,-5.015,-.102),(.398,8.899,.278),(98,66,53),.028,(126,83,55))
                g.box((2.318,-5.451,.022),(.412,8.482,.066),(164,94,73),.007)
                for y in [-7.442,-5.93,-4.417,-2.917,-1.443]:
                    g.box((2.192,y,-.117),(.199,1.411,.233),(84,49,41),.042)
                    g.box((2.081,y,-.074),(.044,.578,.154),(48,29,25),.028)
                    for j in [-1,1]:
                        g.prism([(y+.301*j,-.035),(y+.524*j,-.071),(y+.552*j,-.124),(y+.436*j,-.193),(y+.341*j,-.112)],2.171,2.04,(122,73,55),'X')
                    g.box((2.339,y+.149,.331),(.411,.517,.682),(64,50,42),.041)
                for i in range(4):
                    y=-1.-2.598*i
                    g.box((2.203,y,-1.201),(.173,2.537,1.613),(103,72,61),.031)
                    for n,(h,k) in enumerate([(.402,0),(.33,.015),(.192,.03)]):
                        path=[(y-1.08,-.974),(y-.914,-.974+h-.069),(y-.723,-.974+h),(y+.771,-.974+h),(y+.954,-.974+h-.093),(y+1.139,-.974)]
                        g.prism(path,2.331,2.057-k,[(36,26,24),(95,68,59),(45,30,29)][n],'X')
    # Recessed flutes on either side of the long inclined panel
    for side in [-1,1]:
        with g.at(scale=(side,1,1)):
            for j in range(3):
                y=-3.483-2.805*j
                x0=(1.848 if side<0 else 1.91) if j==0 else 2.012
                g.box((x0+.115,y,-.955),(.179,2.721,1.238),(105,69,56),.016)
                for k,cc in enumerate([(37,26,25),(116,77,62),(44,30,29),(85,56,47)]):
                    top=-.614-.065*k
                    pp=[(y-1.263,-1.104),(y-1.101,top-.201),(y-.865,top-.044),(y-.663,top),(y+.713,top),(y+.941,top-.081),(y+1.156,top-.241),(y+1.279,-1.104)]
                    g.prism(pp,x0+.116,x0-.017*k,cc,'X')
                g.box((x0+.027,y-.108,-.416),(.036,2.455,.072),(88,61,53),.011)
                g.box((x0+.031,y-1.39,-.883),(.071,.059,1.309),(51,33,28),.014)
    from millwork import incline_foundation
    incline_foundation(g)
    # Chamfer the return, then carry the lower slope into the viaduct.
    for field in [g,l]:
        for j,(px,py,pz) in enumerate(field.P):
            if field is g and j >= wall_index and px < -1.72:
                # Set the port masonry behind the copper face. Keep the outer edges of the ramp clear.
                field.P[j]=(px-1.893*smooth(-.615,-2.482,py),max(-10.706,py),pz)
                continue
            if py<-9.119 and abs(px)>2.046:
                field.P[j]=(px,-9.119+(py+9.119)*.182,pz)
                continue
            if py<-5.176 and pz<-.62 and abs(px)<2.041:
                field.P[j]=(px,py,pz-.253*max(0,-py-5.176)**1.106)
    g.box((0,-11.307,-9.44),(4.022,.814,.384),(67,47,39),.05)
    g.box((0,-11.481,-9.628),(4.119,.678,.234),(78,57,44),.062)
    g.finish();l.finish()
    c=Geo(col,m['duct'],'坡顶 • Clasp piers')
    for side in [-1,1]:
        with c.at(scale=(side,1,1)):
            c.box((1.878,.367,-.286),(.296,1.963,2.718),(58,45,43),.046)
            for j,y in enumerate([-.153,.891]):
                x=1.784
                c.box((x,y,-.443),(.421,.392,3.374),(108,76,69),.052)
                c.box((x,y-.19,.862),(.36,.036,.747),(96,62,51),.012)
                c.box((x,y-.114,1.286),(.506,.504,.154),(88,55,44),.031)
                c.box((x,y-.113,1.361),(.416,.434,.027),(116,78,60),.008)
                for k in [0,-.475]:
                    with c.at((x,y-.22,1.233+k)):
                        a=[(-.174,-.023),(-.086,-.129),(-.051,-.221),(.052,-.201),(.086,-.133),(.172,-.025),(.116,-.156),(0,-.289),(-.122,-.169)]
                        c.prism(a,-.051,-.107,(123,84,66),'Y')
                        c.prism([(-.116,-.034),(.111,-.033),(0,-.159)],-.021,-.043,(48,32,29),'Y')
                        c.prism([(-.086,-.447),(-.059,-.287),(0,-.236),(.101,-.294),(.146,-.427),(.132,-.373),(.031,-.326),(-.042,-.368)],-.03,-.066,(129,88,76),'Y')
    c.finish()
    l=Geo(col,m['lit'],'对岸灯 • Red pilot')
    l.orb((2.047,-4.397,-.077),.079,(332,139,27),24,12,(.44,1.21,1.27));l.finish(True)
    set_env(col,m['glow'],'爬升 • Reflected warmth',[
        ((2.012,-4.386,-.102),.492,(102,37,13),(1.09,1.3,1.1)),
        ((1.944,-4.351,-.158),1.021,(33,12,4),(.99,1.34,1)),
        ((.04,-3.04,-1.14),2.991,(31,16,9),(.997,1.319,.74)),
        ((.05,-.191,.72),2.042,(21,11,7),(1.4,1.731,1.39))])
def track_and_banks(col,m):
    g=Geo(col,m['duct'],'道床 • Recessed copper way')
    l=Geo(col,m['lit'],'暗金 • Patinated bronze inlay')
    for y0,y1,xr in [(0,17.168,2.14),(17.168,24.297,1.534),(24.297,32.47,2.16)]:
        g.box(((xr-2.13)*.5,(y0+y1)*.5,.231),(xr+2.13,y1-y0,.597),(41,31,29),.029)
        g.box(((xr-2.14)*.5,(y0+y1)*.5,-.303),(xr+2.14,y1-y0,1.196),(44,37,37),.027)
    g.box((1.482,20.58,.6),(.192,7.394,.321),(83,61,49),.013,(107,85,67))
    for k in range(21):
        g.part('铜廊 • 地板模块 %02d'%(k+1))
        y=.094+k*1.563
        deck_panel(g,-.551,.535,y,y+1.558,.697,(79+k%3*4,63+k%3*3,57+k%3*3),k)
        for sign in [-1,1]:
            with g.at(scale=(sign,1,1)):
                if sign==1 and 11<=k<=15:
                    g.T=g.T@Matrix.Translation((.715,0,0))@Matrix.Diagonal((.651,1,1,1))@Matrix.Translation((-.715,0,0))
                color=tint((103,85,73),.87+(k%4)*.032)
                deck_panel(g,.715,1.982,y,y+1.557,.769,color,k+3,0)
                g.box((.633,y+.779,.678),(.163,1.556,.209),(92,74,55),.015,(134,103,79))
                g.box((.72,y+.779,.676),(.032,1.499,.202),(43,31,27),.009)
                g.box((1.877,y+.773,.526),(.132,1.54,.372),tint(color,.67),.033)
                g.box((1.955,y+.762,.764),(.063,1.527,.057),tint(color,1.21),.013)
                if k%3==1 or k in [12,14]:
                    g.box((1.115,y+.664,.792),(.101,1.164,.031),(41,31,27),.009)
                    g.box((1.115,y+.64,.811),(.089,1.075,.017),(107,57,24),.009)
                    g.box((1.108,y+.633,.825),(.068,1.023,.01),(137,62,31),.005)
                if k in [3,4,10,13]:
                    p=[(.933,y+.737),(1.118,y+.643),(1.219,y+.433),(1.744,y+.23),(1.142,y+.39),(1.092,y+.611)]
                    g.prism(p,.778,.794,(33,26,24))
    g.part('铜廊 • 导轨')
    channel(g,l,-.625,.18,31.62,.757,.019,False)
    channel(g,l,.626,.19,31.62,.748,.018,False)
    l.box((-.625,9.873,.812),(.034,2.712,.013),(226,109,43),.004)
    l.box((-.625,9.886,.818),(.012,2.626,.006),(249,154,85),.002)
    l.box((-.625,19.821,.816),(.031,4.662,.011),(217,104,43),.004)
    g.box((0,.212,.653),(1.61,.231,.096),(61,47,38),.015)
    g.box((0,.257,.697),(1.221,.056,.054),(37,29,26),.011)
    for sign in [1,-1]:
        with g.at(scale=(sign,1,1)):
            g.part('铜廊 • '+('东' if sign>0 else '西')+'侧弧形护板')
            for j in range(15):
                y=.972+2.13*j
                if j in (8,9,10) or sign==1 and j==11:continue
                path=[(1.866,.729),(1.98,.813),(2.093,.933),(2.21,1.109),(2.296,1.281),(2.397,1.522),(2.483,1.815),(3.14,1.826),(3.38,1.573),(3.34,-.491),(1.941,-.439)]
                g.prism(path,y-1.074,y+1.069,(51,41,40),'Y')
                for j1 in range(6):
                    x,z=path[j1];x1,z1=path[j1+1]
                    g.prism([(x,z),(x1,z1),(x1-.022,z1+.027),(x-.022,z+.027)],y-1.057,y+1.051,tint((103,82,69),.93+j*.003),'Y')
                for yy in [y-1.019,y+.997]:
                    g.path([(xx-.031,yy,zz+.035) for xx,zz in path[:7]],.023,(40,31,25),5)
                    g.path([(xx-.034,yy+.052,zz+.031) for xx,zz in path[:7]],.039,(80,61,45),6)
                g.box((2.795,y,1.81),(.619,2.071,.102),(86,75,66),.016,(130,103,81))
                g.box((2.88,y,1.904),(.17,2.074,.113),(76,63,55),.018)
                g.box((2.892,y,1.963),(.114,2.114,.021),(118,100,87),.007)
                g.box((3.112,y,1.793),(.093,2.124,.154),(142,135,126),.027)
                for q in [-1,1]:
                    g.box((2.676,y+.853*q,1.869),(.084,.087,.044),(64,57,50),.025)
                    g.cyl((2.676,y+.853*q,1.895),.022,.018,(40,34,27),8)
                if sign==1 and j in [0,2,3,14]:
                    g.tapered([(2.698,y,.842,.257,.318,.04),(2.698,y,1.894,.17,.218,.04),(2.698,y,2.134,.105,.158,.026),(2.698,y,2.27,.121,.141,.024),(2.698,y,2.336,.132,.166,.04)],(66,51,41))
                    g.box((2.694,y,2.365),(.161,.204,.062),(125,101,72),.021)
            for y in [7.034,10.219,14.258,15.094]:
                with g.at((2.692,y,1.866)):
                    g.box((0,0,-.025),(.407,.361,.161),(89,78,68),.017)
                    g.tapered([(0,0,.033,.304,.269,.038),(.0,.0,.11,.266,.234,.031),(0,0,.126,.21,.175,.034)],(55,42,40))
                    g.cyl((0,0,.14),.143,.057,(116,72,35),8,.152)
                    g.cyl((0,0,.18),.109,.067,(61,43,29),8,.059)
                    g.cyl((0,0,.226),.058,.019,(158,95,46),8)
                    for k in range(4):
                        with g.at(a=k*pi/2):
                            g.prism([(.08,.069),(.052,.181),(.115,.156),(.209,.076),(.168,.029)],-.037,.037,(114,68,35),'Y')
            # A stepped end plate, visible when the camera leaves the broken carriageway.
            if sign==1:
                g.T=g.T@Matrix.Translation((.13,3.099,-.121))@Matrix.Diagonal((1.213,1,1.078,1))
            a=[(1.77,-5.87),(1.76,.414),(2.09,.521),(2.263,.768),(2.522,1.148),(2.737,1.716),(3.106,1.777),(3.329,1.537),(3.483,1.479),(3.61,1.118),(3.704,1.078),(3.681,-5.368)]
            g.prism(a,21.171,21.654,(69,55,47),'Y')
            g.panel(shrink(a,.086),21.165,21.027,(33,26,23),'Y',.117,(97,75,56))
            g.prism([(2.231,.751),(2.28,.613),(2.79,1.197),(3.11,1.263),(3.139,1.449),(2.775,1.447)],21.17,20.963,(63,45,36),'Y')
            g.box((3.01,21.134,-2.419),(1.727,.76,6.42),(52,42,40),.036)
            g.box((3.403,20.896,-2.93),(.227,.313,7.011),(64,51,44),.049)
            g.box((3.497,21.19,-1.277),(.536,.581,4.702),(58,48,45),.017,(98,84,71))
            g.box((3.542,20.872,.994),(.386,.138,.093),(117,98,74),.021)
            g.box((3.293,20.822,1.242),(.384,.188,.091),(87,72,57),.017)
            g.box((3.345,20.717,-1.711),(.183,.121,4.679),(97,78,66),.036)
            if sign==1:
                g.box((2.014,22.111,.136),(.997,2.061,1.278),(60,49,41),.039)
                g.prism([(1.347,.464),(1.664,.802),(1.881,.957),(2.053,1.151),(2.23,1.389),(2.402,1.771),(3.128,1.764),(3.312,1.457),(3.363,-.221),(1.347,-.263)],21.86,23.14,(68,51,43),'Y')
                g.box((2.778,22.473,1.788),(.787,1.519,.092),(90,79,67),.018,(123,101,76))
    g.finish();l.finish()


def lamp_discs():
    s=Shader('环隙 • Raking gold')
    u,y,z=s.split(s.source('ShaderNodeTexCoord','Object'))
    c=s.pigment()
    knee=s.smooth(z,2.57,1.74)
    strip=s.add(.311,s.mul(.61,s.gauss(z,1.994,.806)),s.mul(.433,s.gauss(z,3.249,.388)))
    c=s.scale(c,strip)
    c=s.addv(c,s.scale((53,47,33),s.mul(s.smooth(y,.26,2.362),knee)),s.scale((27,21,16),s.gauss(z,3.217,.632)))
    v=s.smooth(y,13.443,18.222)
    c=s.mix(c,(97,73,55),s.mul(.545,v))
    c=s.addv(c,s.scale((38,21,13),s.mul(s.smooth(y,3.2,1.09),s.gauss(z,2.383,.85))))
    c=s.mult(c,(.926,.92,.91))
    c=s.addv(c,s.scale((27,21,17),s.gauss(z,1.99,.317)))
    return s.finish(c)
def vents(col,m):
    g=Geo(col,m['duct'],'六联风口 • Light wells')
    l=Geo(col,lamp_discs(),'风口灯 • Illuminated throat')
    h=[]
    # A low parapet and a narrow cornice leave the warm circular backlights open.
    g.box((-4.422,9.58,1.51),(.422,32.991,7.596),(62,46,38))
    g.box((-3.39,9.63,.1),(.211,32.288,2.258),(65,53,48))
    g.box((-3.39,9.63,4.766),(.211,32.288,1.989),(69,61,54))
    g.box((-2.74,9.63,.233),(.491,32.291,2.06),(53,39,36),.056)
    for j,yy in enumerate([-1.827,2.969,6.846,11.24,15.344,23.061]):
        with g.at((-2.526,yy,1.131)):
            for side in [-1,1]:
                with g.at(scale=(1,side,1)):
                    g.panel([(.018,-.583),(.025,.064),(.689,.128),(.923,.27),(1.104,.49),(1.274,.45),(1.56,.18),(1.652,-.387),(1.438,-.594)],-.061,.062,(48,36,34),'X',.027,(87,68,55))
                    g.prism([(.034,-.426),(.071,-.122),(.208,-.043),(.431,.017),(.746,-.038),(.966,.253),(1.194,.316),(1.453,-.012),(1.49,-.412)],.019,.082,(73,52,45),'X')
                    g.box((-.53,1.736,1.109),(.176,.221,4.109),(37,28,26),.045,(86,61,49))
                    g.box((-.491,1.647,.61),(.183,.036,3.717),(97,65,54),.008)
                    g.box((-.407,1.781,.771),(.06,.07,3.44),(34,27,24),.008)
                    g.box((.046,1.701,-.043),(.349,.492,.448),(69,46,39),.028)
                    g.box((.083,1.729,.143),(.33,.393,.106),(90,63,52),.017)
    g.box((-2.884,9.63,4.02),(.572,32.291,.533),(49,41,36),.064)
    g.box((-3.286,19.207,2.004),(.381,4.694,3.147),(40,31,29),.118)
    for i in range(4):
        g.box((-3.007,18.331+i*.091,2.306),(.201,.065,3.581),(56+i*5,41,39),.016)
    # Cylinder positions and measured extension of the two moving tips.
    stations=[(-1.827,-2.304,2.23),(2.969,-2.386,2.493),(6.846,-2.313,2.648),(11.24,-2.269,2.648),(15.344,-2.235,2.649),(23.061,-2.211,2.588)]
    extension={
      3:[(103,-2.269),(104.1667,-2.268),(104.66,-2.173),(105,-2.021),(105.3333,-1.895),(105.6667,-1.726),(106,-1.514),(106.3333,-1.343),(106.6667,-1.181),(107,-1.038),(107.333,-.917),(107.66667,-.767),(108,-.694),(108.333,-.63),(108.66667,-.594),(109,-.61)],
      5:[(104,-2.21),(107,-2.12),(107.67,-1.903),(108.,-1.637),(108.33,-1.514),(108.67,-1.332),(109,-1.134),(109.33,-1.042),(110,-.975),(110.3333,-.833),(110.667,-.742),(111,-.635),(111.33,-.561),(111.667,-.52),(112,-.431),(113.,-.311)]
    }
    for i,(y,xx,z) in enumerate(stations):
        g.part('风口 %02d • 轴套与边框'%(i+1))
        l.part('风口 %02d • 分光盘'%(i+1))
        x=-3.273
        wh=.998 if i!=5 else .979
        c=Geo(col,m['copper'],'铜锥 %02d • %s'%(i+1,'Extending lance' if i in extension else 'Fluted spindle'))
        for gg in (g,c,l):
            with gg.at((x,y,z),-pi/2,axis='Y',scale=(1.014,1.32 if gg is not c else 1.221,1)): 
                if gg is g:
                    gg.arc((0,0,0),[(wh,.326),(wh,.071),(wh+.087,-.016),(wh+.61,-.069),(wh+1.17,.252),(wh+1.27,.651),(wh,.694)],(57,45,40),48)
                    gg.ring((0,0,-.029),wh+.15,.043,.052,(109,91,75),48)
                    gg.ring((0,0,-.004),wh+.023,.053,.031,(25,22,23),48)
                    gg.ring((0,0,.109),wh-.019,.027,.031,(92,76,51),48)
                    gg.ring((0,0,.334),wh-.04,.064,.079,(87,67,48),48)
                    for j in range(12):
                        with gg.at(a=j*pi/6):
                            gg.box((wh+.21,0,-.041),(.103,.037,.019),(80,57,44),.007)
                            gg.cyl((wh+.252,0,-.048),.023,.024,(30,22,18),7)
                if gg is l:
                    # Each crescent grades from an outer brass reveal to a recessed hot disc.
                    profile=[(.004,.116),(.37,.116),(.612,.111),(wh-.163,.094),(wh-.125,.072),(wh-.072,.058),(wh-.044,.004),(wh+.008,-.022)]
                    colors=[];surface=[]
                    for r,t0 in profile:
                        layer=[]
                        for j in range(96):
                            ang=tau*j/96
                            layer.append((r*cos(ang),r*sin(ang),t0))
                            color=mix((97,81,68),(186,151,102),.487-.359*cos(ang))
                            fall=1.073-.195*clamp((r-.678)*3.65)
                            colors.append(tint(color,fall))
                        surface.append(layer)
                    gg.loft(surface,colors,caps=False,mode='points')
                    gg.ring((0,0,-.017),wh*.932,.012,.017,(118,94,69),72)
                    gg.ring((0,0,.015),wh*.959,.018,.017,(69,53,35),72)
                    gg.ring((0,0,-.026),wh*.973,.021,.026,(96,72,57),72)
                    for j in range(3):
                        with gg.at(a=tau*j/3+.004):
                            gg.prism([(.34,-.005),(.764,-.006),(.984,-.011),(.965,.004),(.781,.006),(.451,.003)],.032,.052,(84,68,57))
                            gg.prism([(.64,.015),(.714,.024),(.908,.026),(.926,.016)],.071,.021,(151,113,76))
                if gg is c:
                    length=xx-x
                    # The full piston slides back into the recess. Its proportions never stretch.
                    with gg.at((0,0,-length)):
                        from millwork import copper_spike
                        copper_spike(gg)
        pin=c.finish()
        if i in extension:
            for t,pos in extension[i]:key(pin,'location',t,(pos-xx,0,0))
        h.append(((-3.12,y,z-.317),1.084,(48,36,18),(.796,1.13,.936)))
        h.append(((-2.764,y,z-.338),1.976,(28,21,9),(.943,1.082,1.02)))
        for side in [1,-1]:
            g.box((-3.381,y+side*1.447,z),(.297,.335,3.199),(42,36,34),.056)
            g.box((-3.373,y+side*1.342,z+.581),(.228,.238,2.99),(61,48,40),.072)
            g.box((-3.27,y+side*1.816,z+.017),(.198,.287,3.902),(70,53,44),.022,(101,77,56))
            g.box((-3.188,y+side*1.852,z+.013),(.121,.152,3.792),(42,30,28),.029)
            g.box((-3.234,y+side*1.731,z+.013),(.108,.042,3.776),(127,89,61),.007)
            p=[(1.112,1.11),(.562,1.461),(1.411,1.522),(1.554,1.04),(1.303,.749),(1.139,.982)]
            with g.at((-3.216,y,z),scale=(1,side,1)):
                g.prism(p,-.213,.102,(66,53,45),'X')
    g.finish();l.finish()
    set_env(col,m['glow'],'风口 • Soft backlighting',h)

def belly(col,m):
    g=Geo(col,m['duct'],'顶板 • Undercroft')
    l=Geo(col,m['lit'],'拱顶灯 • Ceiling lamps')
    h=[]
    # Longitudinal tracks broken by open bays
    for j in range(8):
        g.part('炉廊 • 顶梁 %02d'%(j+1))
        y=-5.087+4.288*j
        z=4.107
        g.box((.1,y,z+.382),(7.423,4.271,.624),(56,46,44),.081)
        for sgn in [-1,1]:
            with g.at(scale=(sgn,1,1)):
                g.box((.462,y,z-.062),(.381,4.266,.248),(64,47,38),.034)
                g.box((.572,y,z-.216),(.133,4.224,.083),(89,64,47),.014)
                g.box((.352,y,z-.197),(.067,4.231,.055),(81,56,41),.014)
                g.box((.841,y,z-.049),(.331,4.212,.189),(69,51,42),.029)
                g.box((1.482,y,z-.128),(.771,4.172,.372),(57,47,43),.046)
                g.box((1.383,y,z-.316),(.448,3.971,.069),(36,32,32),.026)
                g.box((2.392,y,z-.233),(.638,4.197,.537),(60,50,48),.048)
                g.box((2.529,y,z-.538),(.276,4.251,.112),(80,66,54),.032)
                g.box((2.327,y,z-.429),(.141,4.252,.23),(33,31,32),.014)
                g.box((2.905,y,z-.151),(.432,4.21,.435),(42,34,29),.046)
                g.box((3.286,y,z-.131),(.329,4.103,.367),(62,53,48),.056)
                g.box((3.662,y,z-.373),(.471,4.159,.803),(37,33,35),.043)
                g.box((3.562,y,z-.765),(.347,4.203,.113),(33,32,32),.028)
                for q in [y-1.921,y+1.794]:
                    g.box((1.399,q,z-.431),(.656,.376,.164),(63,46,41),.027)
                    g.box((1.408,q-.074,z-.526),(.742,.081,.039),(89,70,50),.013)
    # Amber pilot lamps hang from the central projecting column
    g.part('炉廊 • 拱底与灯座')
    for i,(x,y,z) in enumerate([(.131,.675,3.056),(.023,21.211,3.516),(-.24,32.1,4.17)]):
        g.box((x,y,3.854),(.461,.705,.659),(54,41,33),.058)
        g.cyl((x,y,z+.247),.193,.462,(76,49,37),12,.231)
        g.cyl((x,y,z+.071),.186,.094,(65,42,29),12,.115)
        l.cyl((x,y,z),.087,.084,(321,149,23),12,.114)
        h.append(((x,y,z-.09),.581,(85,28,9),(1,1,.738)))
        h.append(((x,y,z-.086),1.661,(34,10,4),(1.2,.847,.47)))
    # Upper lintels beyond the last hazard field
    g.box((1.721,18.497,4.106),(2.340,6.263,1.267),(47,41,38),.071)
    g.box((1.718,18.581,3.517),(2.257,6.714,.242),(34,33,33),.036)
    g.box((-.481,25.946,4.371),(6.684,6.581,.881),(52,42,36),.127)
    for k in range(3):g.box((2.051,25.612,3.276+.125*k),(3.311,5.932-.123*k,.134),(65,61,58),.039)
    g.finish();l.finish()
    set_env(col,m['glow'],'顶灯 • Warm haze',h)
    r=Geo(col,m['lit'],'子午灯 • Meridian lens');r.orb((-.469,23.694,3.626),.024,(298,367,394),12,7,(1,1,.46));r.finish(True)
    lamp=scanner(col,m,m['beam'],'断桥',(-.469,23.694,3.63),(.061,-.138,-1),1.104,4.672,fixture=False,brightness=1.02)
    for t,dr,k in [(94.,(-.02,-.22,-1),1.),(101.4,(-.046,-.346,-1),1.02),(106.27,(.031,-.288,-1),1.01),(109.,(.062,-.265,-1),.988),(111.3,(.117,-.391,-1),.935),(111.81,(.087,-.564,-1),.927),(112.39,(.064,-.721,-1),.609),(113.,(.034,-.81,-1),.576)]:
        key(lamp,'rotation_quaternion',t,Vector(dr).to_track_quat('Z','Y'))
        key(lamp,'scale',t,(.875*k,.875*k,3.456*k))
def masonry(col,m):
    g=Geo(col,m['duct'],'崩落 • Broken lintels and rubble')
    r=random.Random(7322)
    for a,b,t,n in [(-.883,14.191,.977,46),(-.312,22.664,1.13,76)]:
        g.part('断裂石板 • '+('东' if b>16 else '西'))
        for j in range(n):
            angle=r.uniform(-pi,pi)
            k=r.uniform(.03,1.)
            x=a+cos(angle)*k*(1.113 if b>16 else .887)
            y=b+sin(angle)*k*1.11
            count=r.randint(4,7)
            height=r.uniform(.083,.36)*(.9-k*.35)
            length=r.uniform(.103,.408)*(1.205-.385*k)
            z=.694+height*.34+(t-.714)*(1-k)+.077*r.random()
            points=[]
            tilt=r.uniform(.05,.71)
            for i in range(count):
                alpha=i*tau/count+r.uniform(-.14,.14);rr=r.uniform(.651,1)
                points.append((length*rr*cos(alpha),length*rr*.721*sin(alpha)))
            hue=tint((167,154,131) if b<16 else (93,78,67),r.uniform(.53,1.15))
            with g.at((x,y,z),r.uniform(-pi,pi)),g.at(a=tilt,axis='Y'):
                g.prism(points,-height*.52,height*.48,tint(hue,.511),end=shrink(points,.143))
                g.prism(shrink(points,.148),height*.477,height*.51,hue)
                g.prism(shrink(points,.176),height*.51,height*.533,tint(hue,1.117))
                if j%5==0:g.beam((0,0,height*.541),(*points[1],height*.542),.006,.008,(26,23,20))
    g.part('铜廊 • 散落铜饰')
    for x,y,z,tilt,a in [(-1.418,7.682,.889,-.749,-.32),(.842,8.196,.762,.16,-.74),(.74,9.661,.829,-.72,-.91),(1.214,9.779,.802,.081,.632),(-.279,12.295,.737,.17,-.167),(1.539,14.086,.866,.168,-.616),(-1.641,13.69,.828,-.049,.113)]:
        with g.at((x,y,z),a),g.at(a=tilt,axis='Y'):
            g.box((0,0,0),(.514,.289,.176),(88,51,40),.026,(134,91,70))
            g.box((.119,0,.093),(.141,.31,.059),(124,64,43),.021)
            g.box((-.131,0,.071),(.142,.286,.07),(57,42,38),.012)
            g.box((.108,-.003,.126),(.033,.322,.01),(158,98,67))
    # Extra bounce on the exposed top faces of the pale shards
    for k,(x,y,z) in enumerate(g.P):
        if y>21:g.P[k]=(x,y+.867,z-.107)
    g.finish()
    # Firefly-thin reflection from the last searchlight, on a cracked inset
    h=Geo(col,m['add'],'电光线 • Blue archive')
    for j,y in enumerate([21.425,22.263]):
        path=[(-.926,y+.117,.843),(-.716,y,.823),(-.264,y-.003,.825),(.05,y,.832),(.164,y+.124,.839)]
        if j==1:path=[(x,y1+(.14 if 0<i<4 else -.084),z) for i,(x,y1,z) in enumerate(path)]
        path=[((x+.344)*.743-.329,y1-.197,z) for x,y1,z in path]
        path=[q for a,b in zip(path[:-1],path[1:]) for q in (a,(lerp(a[0],b[0],.55)+.004,lerp(a[1],b[1],.55)+.014,a[2]-.006))]+[path[-1]]
        h.path(path,.0038,(118,167,204),5)
    ob=h.finish()
    for t,k in [(110,.1),(111,.27),(111.66,.87),(112.3,1.),(113.33,.3)]:key(ob,'color',t,(1.,1.,1.,k))
def windows(col,m):
    # Side light shining across the tunnel. The near rim remains open onto the second canal.
    s=Shader('天窗 • Bright end and reflected galleries')
    x,y,z=s.split(s.source('ShaderNodeTexCoord','Object'))
    c=directional(s,mineral(s,s.pigment(),.67),.55,.15,.63)
    d=s.mul(s.dist(),1/DS)
    c=s.mix(c,(117,118,120),s.mul(.732,s.smooth(d,4.1,21.7)))
    c=s.mix(c,(179,176,170),s.mul(.82,s.smooth(y,22.1,34.12)))
    c=s.mix(c,(38,41,44),s.smooth(z,3.1,-6.1))
    c=s.mix(c,(65,67,69),s.mul(.575,s.smooth(y,15.614,6.313),s.smooth(z,2.471,1.533)))
    c=s.addv(c,s.scale((28,34,39),s.mul(s.smooth(z,4.214,10.),s.gauss(y,9.42,3.491))))
    c=s.addv(c,s.scale((54,49,46),s.mul(s.smooth(y,21.441,32.744),s.smooth(x,6.623,-1.172),s.gauss(z,2.771,2.721))))
    sign=s.mul(s.smooth(y,30.,34.883),s.smooth(z,.21,1.816))
    c=s.mix(c,s.scale(s.pigment(),s.add(.913,s.mul(.191,s.gauss(z,2.271,1.015)))),sign)
    M=s.finish(c)
    g=Geo(col,M,'天井 • Eastern galleries')
    g.box((12.41,-2.729,-.69),(2.011,27.251,32.714),(83,84,86))
    g.box((12.41,31.12,-.69),(2.011,12.006,32.714),(83,84,86))
    g.box((12.41,18.1,9.38),(2.011,17.06,10.23),(83,84,86))
    # Keep the distant light shaft visible down to its basalt sill.
    # The east bridge passes through the middle bay. Carry the sunlit screen over the lintel.
    g.box((14.121,12.403,5.393),(.811,9.212,25.432),(93,96,99))
    g.box((14.121,26.576,5.393),(.811,6.328,25.432),(93,96,99))
    g.box((14.121,20.214,10.888),(.811,6.59,14.451),(93,96,99))
    g.box((14.121,20.218,-4.973),(.811,6.49,4.791),(61,66,69))
    g.box((13.889,20.224,3.516),(.969,6.614,.577),(86,90,93),.091)
    g.box((13.823,20.223,3.228),(.789,6.557,.128),(59,67,69),.027)
    for sd in [-1,1]:
        with g.at((13.69,20.314,0),scale=(1,sd,1)):
            g.box((.213,3.187,.305),(.971,.486,6.237),(63,65,68),.054)
            g.prism([(2.079,3.53),(2.291,3.039),(2.669,2.753),(2.887,2.413),(3.221,1.837),(3.241,3.551)],-.112,.576,(76,81,84),'X')
            g.box((-.128,3.038,1.327),(.237,.092,3.63),(67,72,74),.014)
            g.box((-.202,3.136,1.423),(.176,.107,3.971),(102,104,108),.018)
    g.box((11.848,19.157,6.61),(1.314,3.131,7.28),(70,73,77),.171)
    g.box((11.225,17.862,8.489),(.55,1.118,11.491),(88,95,99),.069)
    g.box((10.851,17.43,7.573),(.422,.471,11.713),(76,76,81),.026)
    for j in range(3):
        g.box((10.812-j*.11,16.924+.083*j,7.121),(.091,.191,11.861),(138,136,128),.013)
    # High screen along the right side as the carriageway rises.
    g.box((3.73,-5.213,1.098),(.308,6.68,3.711),(35,30,31),.122)
    g.box((3.586,-5.228,2.942),(.783,6.723,.161),(59,42,39),.042)
    for a in [-8.11,-6.32,-4.53,-2.74]:
        g.box((3.432,a,1.173),(.558,.223,3.665),(76,56,51),.041)
    g.box((6.421,36.28,3.481),(31.88,1.411,37.715),(217,211,206))
    g.box((-7.169,23.531,-1.1),(2.941,24.671,24.901),(76,72,70))
    g.box((3.159,13.209,-14.69),(31.576,52.131,1.698),(42,44,46))
    for k in range(9):
        if 5<=k:continue
        y=-7.711+k*4.284
        g.box((10.938,y,-2.879),(1.226,3.977,17.515),(91,91,92),.199)
        for side in (1,-1):
            g.box((10.271,y+side*1.772,-2.782),(.392,.261,15.897),(65,68,71),.049)
            g.box((10.109,y+side*1.441,-2.063),(.382,.334,15.648),(109,106,98),.054)
        for z in [1.974,-3.716]:
            with g.at((10.294,y,z),-pi/2,axis='Y'):
                g.cyl((0,0,0),1.322,.468,(52,56,59),28)
                for j in range(3):g.ring((0,0,.21+j*.052),1.253-j*.217,.112,.181,(95,99,103) if j!=1 else (58,58,62),38)
                g.cyl((0,0,.583),.84,.732,(66,62,62),8,.196)
                g.cyl((0,0,.962),.16,.062,(38,42,43),8,.112)
                g.prism([(-1.664,.062),(-1.339,-.297),(-1.192,-.194),(-1.178,.147),(-1.372,.291)],.183,.392,(146,125,96))
    g.finish()
    l=Geo(col,M,'出口 • Daybreak')
    l.box((0,35.38,2.85),(22.979,.25,3.569),(151,149,149))
    l.box((0,34.921,.396),(22.88,.148,1.984),(108,106,104))
    for x in (-4.63,.438,4.811,7.13):
        k=.25 if x<3 else 1.21 if x<6 else .52
        with l.at((x,34.386,1.38),scale=(k,k,k)):
            l.tapered([(0,0,-.79,1.68,.772,.218),(0,0,.238,1.147,.669,.167),(0,0,.778,.73,.55,.132),(0,0,1.022,.21,.226,.061)],(129,125,121))
            for sign in [-1,1]:
                with l.at(scale=(sign,1,1)):
                    l.prism([(.026,.671),(.127,.822),(.374,1.247),(.413,.743),(.529,.218)],-.19,.187,(129,127,123),'Y')
                    l.box((.072,-.094,1.161),(.036,.064,.49),(162,146,137))
    l.finish()
    gl=set_env(col,m['glow'],'远廊薄霭 • Starlit mist',[((-.338,32.555,2.432),4.48,(113,104,95),(1.776,.754,.534)),((1.759,32.822,2.976),3.952,(84,79,71),(1.846,1,.423)),((3.849,31.323,2.716),4.611,(51,48,46),(1.981,.958,.612))])
    h=set_env(col,m['glow'],'天际 • Overexposed skylight',[
        ((.02,25.617,2.659),2.164,(148,141,135),(2.42,.751,.673)),
        ((.76,20.56,2.66),2.448,(91,87,85),(2.02,.817,.702)),
        ((3.373,23.695,2.412),3.015,(62,56,51),(3.12,1.21,.81)),
        ((0,19.982,2.611),3.168,(36,29,25),(2.481,1.134,1.04)),
        ((.06,14.652,2.27),3.036,(58,49,41),(1.93,.711,.82))])
    for t,k in [(94,.03),(95.6,.11),(96.7,.45),(97.6,.71),(98.9,.98),(100.3,.941),(101.8,.417),(106,.291),(108.7,.281),(111.6,.281),(112.57,.27)]:key(h,'color',t,(1.,1.,1.,k))
def environment(col,m,path):
    streaks(col,m,path,[
        (94.438,1114,143,1071,96,1.01,4.11,.066,(129,194,250)),
        (95.6,836,82,749,67,1.38,4.14,.181,(87,135,221)),
        (97.325,217,718,-4,842,1.51,2.37,.121,(91,153,249)),
        (98.336,102,668,181,579,6.46,1.768,.072,(105,198,301)),
        (99.44,109,497,206,451,1.153,4.02,.146,(109,173,182)),
        (100.52,1355,560,1537,813,2.279,2.116,.122,(143,199,239)),
        (101.672,0,349,156,273,2.865,2.7,.118,(86,172,244)),
        (102.172,1333,433,1444,570,3.16,1.714,.126,(159,208,191)),
        (104.584,312,331,83,426,1.15,2.41,.121,(82,144,241)),
        (106.028,601,86,114,46,2.52,2.63,.097,(113,172,255)),
        (108.521,288,377,65,468,1.27,2.92,.105,(114,164,236))])
    long_dust(col,m,'暖光',[((-.438,-4.571,2.512),(1.434,6.682,.41),.642,101,.066),((.126,4.752,2.191),(-.78,7.166,.049),.748,92,.068),
        ((.119,15.772,1.384),(-1.014,21.114,-.956),.465,117,.054)],12)
def build_duct(parent,m,cam):
    path,base=furnace_coords();camera_segment(cam,path[1:],base,DS,0)
    root=field_root(parent,'中心 • 炉廊坐标系',base,0,DS)
    m.update(duct=ramp_shader(),copper=duct_metal(),glass=shader_glass(),hazeD=shader_splash())
    steps=coll('06.1  登高 • Climb',parent)
    ascent(steps,m)
    visible_group(steps,85.345,115.45)
    track_and_banks(coll('06.2  轨枕 • Track',parent),m)
    vents(coll('06.3  风口 • Spindles',parent),m)
    belly(coll('06.4  顶板 • Ceiling',parent),m)
    masonry(coll('06.5  碎石 • Ruins',parent),m)
    cells(coll('06.6  琥珀场 • Sentinel corridor',parent),m,path)
    west=coll('06.7  远眺 • Open windows',parent)
    windows(west,m)
    visible_group(west,93.6,123.63)
    environment(coll('06.8  飞火 • Glints',parent),m,path)
    adopt(parent,root)
    visible_group(parent,89.7333,115.45)

