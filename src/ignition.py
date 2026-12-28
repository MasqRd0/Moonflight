from utility import *
def charged():
    s=Shader('星火 • Glowing filaments')
    f=s.source('ShaderNodeObjectInfo','Alpha')
    return s.finish(s.pigment(),f,True)
def flare_shader():
    s=Shader('耀斑 • Gold and white')
    obj=s.source('ShaderNodeTexCoord','Object')
    u,v,z=s.split(obj)
    n=s.noise(s.mult(obj,(1.,1.03,1.4)),3.71,3,.646,.16)
    t=s.source('ShaderNodeObjectInfo','Alpha')
    f=s.facing()
    lum=s.add(s.mul(.816,f),s.mul(.282,n),s.mul(.227,s.gauss(u,.22,.591)))
    c=s.mix((253,93,3),(259,226,17),s.smooth(lum,.036,.499))
    c=s.mix(c,(292,259,150),s.smooth(lum,.611,1.21))
    c=s.addv(c,s.scale((171,171,143),s.mul(t,s.smooth(lum,.934,1.232))))
    c=s.mult(c,s.scale(s.pigment(),1/255.))
    return s.finish(c)
def key_spark(ob,path,t,rows,dep=1):
    for row in rows:
        i,x,y,size,power,*rot=row
        ti=t+i/60.
        cen,q,f=pose_at(path,ti)
        key(ob,'location',ti,shot_point(path,ti,x,y,dep))
        ob.rotation_mode='QUATERNION'
        key(ob,'rotation_quaternion',ti,q@Quaternion((0,0,1),radians(rot[0] if rot else 0)))
        key(ob,'scale',ti,(max(.0001,size*dep/f),)*3)
        key(ob,'color',ti,(1.,1.,1.,power))
    show_for(ob,t+rows[0][0]/60,t+(rows[-1][0]+1)/60)
    linear(ob)
def spark_star(g,x,y,z,w,r,color):
    path=[]
    for j in range(4):
        for k in range(9):
            a=tau*j/4+k*pi/18
            t=max(abs(cos(a)),abs(sin(a)))
            rr=w/(1.+abs(sin(2*a))**.674*4.412)
            path.append((x+rr*cos(a)*r,y+rr*sin(a),z))
    # radial fan lets the edges cool toward the tips
    for i,p in enumerate(path):
        q=path[(i+1)%len(path)]
        g.gradient([(x,y,z),p,q],[tint(color,1.884),color,color])
def soft(g,p,rx,ry,col,segments=32,hot=False):
    x,y,z=p
    ring=[.0,.1,.238,.356,.489,.619,.746,.831,.932,1.]
    colors=([1.,1.,.943,.824,.599,.431,.236,.104,.037,0.] if hot else [1.,.969,.878,.691,.479,.337,.229,.133,.051,0.])
    def point(v,t):return (x+rx*v*cos(t),y+ry*v*sin(t),z)
    for j in range(segments):
        a=j*tau/segments;b=(j+1)*tau/segments
        for i,(r0,r1) in enumerate(zip(ring,ring[1:])):
            c0=tint(col,colors[i]);c1=tint(col,colors[i+1])
            if i==0:g.gradient([p,point(r1,a),point(r1,b)],[c0,c1,c1])
            else:g.gradient([point(r0,a),point(r1,a),point(r1,b),point(r0,b)],[c0,c1,c1,c0])
def particles(col,m,path,hit,second=False):
    r=random.Random(8130+int(second))
    tip=(335,518) if not second else (-124,798)
    flash=Geo(col,m['fire'],'炽色 • Initial scatter')
    for radius,c in [(.644,(637,551,388)),(.949,(483,397,248)),(1.587,(276,165,43))]:
        soft(flash,(0.,0.,radius*.004),radius,radius*.925,c,31,True)
    # Asymmetry follows the direction of travel across the aperture
    angles=[.343,.931,1.65,2.422,3.214,3.68,4.32,4.965,5.851] if not second else [.262,.799,1.425,2.226,4.0,5.973]
    for j in range(21):
        a=r.choice(angles)+r.gauss(0,.054)
        length=r.uniform(.47,1.122)
        with flash.at(a=a):
            soft(flash,(length*.746,0,.016+j*.001),length*1.21,r.uniform(.109,.318),r.choice([(403,241,98),(346,251,137),(307,202,88)]),16,True)
    sun=flash.finish(True)
    if second:
        keys=[[0,-148,782,1068,1.,3],[1,-222,832,1156,.81,0],[2,-321,1051,1161,.153,-1]]
    else:
        keys=[[0,485,401,697,1,5],[1,442,427,729,1.,4],[2,351,450,774,.94,3],[3,284,489,836,.884,1],[4,151,573,890,.718,-1],[6,-147,624,943,.49,-2],[7,-349,634,965,.1,-2]]
    key_spark(sun,path,hit,keys,.271)
    jet=Geo(col,m['fire'],'弧光 • Thin blades')
    for j in range(61):
        a=r.choice(angles)+r.gauss(0,.107)
        with jet.at(a=a):
            x=r.uniform(.12,.328);w=r.uniform(.004,.066);l=r.uniform(.353,1.886)
            if j%11==0:l*=1.32
            c=r.choice([(401,225,73),(472,333,126),(255,152,21),(412,222,51)])
            z=r.uniform(.0,.091)
            jet.gradient([(x,-w,z),(x,w,z),(l,0,z+.044)],[c,c,(0,0,0)])
    key_spark(jet.finish(),path,hit,[[a,x,y,w*(.581+.111*a),pow(k,2)*.861,q] for a,x,y,w,k,q in keys],.257)
    # Luminous surface formed from overlapping teardrops normal to the wavefront.
    mass=Geo(col,m['flame'],'金焰 • Front')
    mass.orb((0,0,0),1.,(254,255,255),36,17,(.892,.426,.197))
    for j in range(17):
        angle=r.gauss(0,.219)
        with mass.at((r.uniform(-.121,.18),r.gauss(0,.099),r.uniform(-.053,.035)),angle):
            power=r.uniform(.807,1.062)
            mass.orb((r.uniform(-.077,.192),0,0),1.,(255,264*power,266*power),23,10,(r.uniform(.479,.978),r.uniform(.142,.369),r.uniform(.065,.167)))
    if second:
        keys=[[1,-268,862,184,.07,32],[2,151,731,423,.301,32],[3,216,655,551,.387,32],[4,324,516,824,.349,32],[5,411,437,1019,.387,32],[6,612,542,1278,.006,32]]
    else:
        keys=[[2,338,413,268,.69,31],[3,274,422,388,.71,31],[4,191,394,619,.67,27],[5,237,398,737,.86,21],[6,368,311,831,.96,14],[7,511,228,907,.98,12],[8,781,417,1264,1.,11],[9,634,732,1284,.84,13]]
    key_spark(mass.finish(True),path,hit,keys,.222)
    bloom=Geo(col,m['fire'],'燃晕 • Warm wake')
    soft(bloom,(0,0,-.035),1.381,.876,(393,149,23),32,True)
    soft(bloom,(0,-.027,-.041),1.631,1.273,(237,94,31))
    key_spark(bloom.finish(True),path,hit,[[a,x,y,w,.736,q] for a,x,y,w,k,q in keys],.232)
    # A prismatic, fast-moving line against hot fog
    if second:
        runs=[[[3,236,1260,770,.74,30],[4,757,644,851,1.,31],[5,1094,597,900,1.,32],[6,1433,731,825,1.,35]]]
    else:
        runs=[[[3,437,471,639,1.,15],[4,871,218,798,1.,19],[5,1307,76,678,1.,16],[6,1920,-89,515,.84,16]],[[4,1272,599,421,.673,92],[5,1286,463,643,1.,94],[6,1291,380,667,.873,93],[7,1278,292,796,.99,93],[8,1368,-67,956,1.,94]]]
    for rows in runs:
        g=Geo(col,m['fire'],'电弧 • Ejected streak')
        g.prism([(-1,0),(-.861,.014),(.804,.009),(.973,.004),(1,0),(.914,-.009),(-.761,-.015)],-.001,.001,(739,524,299))
        g.gradient([(-1.,0,0),(-.837,.049,0),(.679,.036,0),(1,0,0),(.611,-.04,0),(-.789,-.047,0)],[(37,17,2),(192,83,16),(216,107,26),(33,13,4),(211,112,39),(164,89,23)])
        key_spark(g.finish(),path,hit,rows,.174)
    if second:return
    # Distinct afterglow, petal-like fragments and four-point stars receding across the left edge.
    glow=Geo(col,m['glow'],'二度闪光 • Split-second bloom')
    glow.orb((0,0,0),1.31,(409,302,131),32,15,(1.,1.,.186))
    glow.orb((.12,.034,.039),.932,(273,242,201),32,15,(1.,1.,.152))
    key_spark(glow.finish(True),path,hit,[[6,719,478,797,.136],[7,718,451,922,.226],[8,737,355,957,1.],[9,544,451,1077,.841]],.553)
    g=Geo(col,m['flame'],'余火 • Flame tongue')
    g.orb((-.123,-.057,0),1.,(255,218,148),26,12,(.861,.187,.109))
    for j in range(6):
        with g.at((-.184,-.036,.016),r.gauss(.0,.086)):
            g.rod((-.714,0,0),(.917-r.uniform(0,.33),0,.0),r.uniform(.157,.231),(255,219,111),.003,16)
    keys=[[8,542,771,853,.037,19],[9,445,646,762,.061,14],[10,299,612,735,.012,17],[11,203,681,806,.02,19],[12,184,743,901,.011,21],[13,87,816,842,.004,23],[14,-27,1001,819,.003,26],[15,-142,1229,783,.003,27]]
    key_spark(g.finish(True),path,hit,keys,.148)
    g=Geo(col,m['fire'],'流火 • Afterglow')
    soft(g,(-.101,-.066,0.),1.268,.487,(283,131,29))
    key_spark(g.finish(True),path,hit,[[a,x,y,w,1.,q] for a,x,y,w,k,q in keys],.138)
    for j,rows in enumerate([[[9,611,388,82,.622],[10,573,398,97,1.],[11,511,396,128,1.],[12,391,405,177,1.],[13,183,424,237,.91],[14,-131,467,282,.437]],[[9,330,225,121,1.],[10,191,279,124,1.],[11,42,308,153,1.],[12,-264,374,184,1.]],[[9,1142,179,83,1.],[10,1171,151,87,1.],[11,1272,84,109,1.],[12,1448,36,127,.84],[13,1672,-169,146,.6]]]):
        g=Geo(col,m['fire'],'星芒 • Diffracted light')
        spark_star(g,0.,0.,0.,1.,1.03,(393,262,42))
        key_spark(g.finish(),path,hit,rows,.166)
        h=Geo(col,m['fire'],'星芒 • Aura')
        soft(h,(0,0,0),1.46,1.46,(273,172,37))
        key_spark(h.finish(True),path,hit,rows,.163)
def bursts(col,m,path):
    m.update(fire=charged(),flame=flare_shader())
    particles(col,m,path,144.65)
    particles(col,m,path,145.7666667,True)

