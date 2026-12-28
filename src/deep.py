from core import *
from atmosphere import glow_geo
def make_bridge(col,mat):
    c=(84,91,94);top=(100,108,111);D=(47,52,59)
    g=Geo(col,mat,'层桥 • Vault and voussoirs')
    # local front lip at Y=0. Deck depth 8.85. Main arch intersects the side walls.
    path=[(-27,-31),(-25,-31),(-24,-27),(-23,-24),(-22,-17)]
    for i in range(29):
        a=i*pi/28
        path.append((-21.9*cos(a),-18+11.35*sin(a)))
    path.extend([(22,-17),(23,-24),(24,-27),(25,-31),(27,-31),(27,-.3),(21,-.3),(17,-1.2),(12,-1.45),(3.7,-1.6),(-3.7,-1.6),(-12,-1.45),(-17,-1.2),(-21,-.3),(-27,-.3)])
    g.prism(path,.55,8.08,c,'Y')
    g.box((0,4.45,-2.62),(45,7.8,2.6),c,.32)
    for frm in [.32,8.32]:
        with g.at((0,frm,-18),pi/2,axis='X',scale=(1,.533,1)):
            g.arc((0,0,0),[(21.5,0),(22.9,0),(23.4,.74),(21.5,.65)],(75,83,89),48,0,pi)
    # Inset front molding follows a flattened arch
    for j in range(24):
        a1=j*pi/24+.002;a2=(j+1)*pi/24-.002
        a0=[(-21.9*cos(a1),-18+11.35*sin(a1)),(-21.9*cos(a2),-18+11.35*sin(a2))]
        g.prism(a0+[(u*1.047,v+1.19) for u,v in a0[::-1]],.18,.63,(99,103,107),'Y')
    for side in (-1,1):
        with g.at(scale=(side,1,1)):
            g.prism([(19.9,-14),(25,-13),(28,-14),(28,-32),(23.6,-30),(21.3,-20)],-.22,9.14,(59,69,76),'Y')
            g.tapered([(24.1,4.48,-36,8.2,12.3,1),(23.1,4.48,-24,8.9,12.3,1),(22.55,4.48,-16,9.4,13.5,1),(22.1,4.48,-12.4,8.1,11.7,1.2)],(43,46,48))
            g.box((24.2,4.6,-12.5),(7.5,10.1,22.6),(42,47,50),.55)
            g.prism([(15.8,-10.5),(17.2,-12.4),(18.4,-15),(19.2,-19.2),(19.9,-28),(20.1,-39),(26.1,-38),(26.1,-4.2),(17.7,-4.2)],.41,8.05,(56,58,61),'Y')
            g.box((22,4.5,-13),(4,9.6,2.2),(77,81,84),.29)
            g.box((22,4.55,-7.2),(4.4,9.3,8.7),(71,78,82),.55)
    from azure import bridge_deck,arch_course
    bridge_deck(g);arch_course(g)
    return g.finish()
def bridge_stack(col,m):
    ob=make_bridge(col,m['bridge'])
    # Bridge spacing was fitted from the height of each arch in the dive
    ps=[(0,248.4,-69.5),(0,190.3,-106.9),(0,141.6,-146.2),(0,90.874,-178.687),(0,45.47,-207.78),(0,19.073,-253.08)]
    # The dedicated bridge meshes are linked instances to keep editing predictable.
    ob.location=ps[3];ob.name='04 • 近掠桥  │  Flyover'
    for i,p in enumerate(ps):
        if i==3:continue
        sc=[(1.09,1.,1.272),(1.128,1.,1.183),(1.139,1.,1.15),(1.,1.,1.),(1.061,.904,1.12),(1.122,.661,1.14)][i]
        copy_geo(ob,f'{i+1:02d} • 叠桥  │  Span',p,scale=sc)
def canyon_walls(col,m):
    c=m['well'];g=Geo(col,c,'井壁 • Shafts and stringers')
    h=Geo(col,m['hull'],'肩台 • Parapet springers')
    l=Geo(col,m['lit'],'检修光口 • Running lights')
    # Keep the side passage through the west cliff (−X) open for the bank at 00:69
    for side in [-1,1]:
        group='西' if side<0 else '东'
        g.part(group+'井 • 轴壁')
        h.part(group+'井 • 肩台')
        with g.at(scale=(side,1,1)),h.at(scale=(side,1,1)),l.at(scale=(side,1,1)):
            for y0,y1,z0,z1 in [(14,45,-480,-29),(45,298,-158,-19),(45,298,-502,-300),(45,161,-302,-155),(204,298,-302,-155)]:
                g.box((40,(y0+y1)/2,(z0+z1)/2),(29,y1-y0,z1-z0),(13,19,24))
            g.box((32,165,-20),(16.8,243,7.1),(19,26,36),.72)
            for i in range(13):
                if i%4==0:g.part(group+f'井 • 檐台 {i//4+1}')
                y=52.6+i*18.91
                g.box((34.1,y,-15.82),(21.8,18.73,3.77),(23,35,50),.35,(32,48,64))
                g.box((34.1,y,-13.93),(18.8,17.3,.44),(22,34,45),.18)
                g.box((34.1,y-.12,-13.58),(11.6,14,.45),(18,27,35),.13)
                g.box((24.3,y,-12.85),(1.74,18.79,1.89),(32,38,46),.21)
                g.box((25.56,y,-13.34),(.62,18.2,.29),(57,38,48))
                if i%2==0:
                    g.box((33.5,y+3.2,-13),(10.1,1.13,1.77),(27,34,44),.2)
                g.box((42.05,y,-13.1),(1,18.86,1.93),(23,33,43),.14)
                h.box((49.4,y,-26),(14,18.79,8),(20,27,34),.6)
            g.box((34,43.5,-15.43),(22.4,3.2,4.39),(31,48,70),.5)
            g.prism([(28,-15),(33,-22),(34,-21),(36,-21),(37,-22),(42,-15)],40.56,43.8,(13,20,26),'Y')
            for i,y in enumerate([21,49.8,96.45,145.9,194.6,252.7,291]):
                g.part(group+f'井 • 竖肋 {i+1}')
                hi=-17 if i else -25
                for z0,z1 in ([(-453,hi)] if not 174<y<205 else [(-154,hi),(-453,-297.0)]):
                    z=(z0+z1)/2;d=z1-z0
                    g.box((24.71,y,z),(4.3,11.5,d),(16,23,31),.45)
                    g.box((22.7,y,z),(2.8,6.7,d-.9),(19,28,35),.44)
                    g.box((21.37,y,z),(1.1,4,d-4),(12,20,26),.35)
                    for r in [-1,1]:
                        g.box((22.98,y+r*5.1,z),(1.48,.87,d-3),(24,32,39),.16)
                        g.box((22,y+r*3.1,z),(1.3,.46,d-6),(27,35,40),.076)
                    for k in np.arange(z1-13,z0,-61.):
                        g.box((23,y,k),(6.65,13.82,3.22),(21,31,38),.43)
                        g.box((23,y,k-2.6),(5.23,10.06,2.67),(15,22,27),.35)
                if i:
                    for k in range(4):
                        h.box((25.26+k*2.58,y,-13.13),(1.87,2.4,2),(27,32,38),.29)
            for j in range(5):
                y=[34,72,119,221,273][j]
                g.part(group+f'井 • 叠板 {j+1}')
                half=10 if j==0 else 18
                for k in range(5):
                    z=-62-72*k
                    poly=[(y-half,z+29),(y-half+4,z+34),(y+half-4,z+34),(y+half,z+29),(y+half,z-18),(y+half-4,z-24),(y,z-34),(y-half+4,z-24),(y-half,z-18)]
                    g.panel(poly,25.67,24.84,(11,18,24),'X',.064,(22,30,36))
                    g.prism(shrink(poly,.19),24.75,24.58,(14,23,30),'X')
                    g.prism(shrink(poly,.22),24.56,24.32,(11,17,24),'X')
                    with g.at((24.4,y,z+12),pi/2,axis='Y'):
                        for rr in [half*.74,half*.59,half*.52]:
                            g.ring((0,0,0),rr,.72,.68,(16,24,31),32)
                    g.box((24.22,y,z-13),(.67,.84,21),(23,32,38),.17)
                for j2 in (-1,1):
                    g.box((24.65,y+j2*(half-.9),-165),(2.5,.92,252),(17,24,34),.26)
            g.part(group+'井 • 底闸')
            # projecting mechanisms on the sides
            for k,(y,z) in enumerate([(65,-98),(172,-78),(73,-321),(223,-226)]):
                if k in (0,1,3):continue
                g.tapered([(15,y,z-2,14,4,.5),(13,y,z,20,6,1),(16,y,z+2,15,6,1)],(15,21,25))
                for j in [-1,1]:
                    g.prism([(3,z),(10,z-1.8),(24,z-3.1),(24,z+3.1),(10,z+1.8)],y+j*2-1,y+j*2+1,(18,22,28),'Y')
            g.box((33,293,-310),(32,17,582),(16,20,24))
            g.box((27,288,-12),(12,22,16),(26,39,51),.67)
            for k in range(32):
                l.box((24.83,58+k*6.7,-13.79),(.62,2.0,.45),(61,35,37))
            g.part(group+'井 • 连拱墩')
            # Deep continuous returns where the camera plunges over the gate
            for k,y0 in enumerate([24,54,95.8,145]):
                g.tapered([(24.4,y0,-433,10,15,2),(24.1,y0,-223,11.8,15.2,1.2),(23.6,y0,-204,10,14,1.2),(23.6,y0,-190,8.1,12.1,1.2),(23.8,y0,-159,6.6,12.1,1.2)],(14,19,21))
                for j in (-1,1):
                    g.box((20.1,y0+j*5.9,-203.3),(2.32,3.18,56.6),(15,18,21),.67)
            g.part(group+'井 • 下层退台')
            g.tapered([(47,18,-491,62,65,12),(48,14,-320,64,58,8),(44,11,-266,51,52,7),(40,14,-196,41,39,3),(44,18,-130,40,31,4)],(12,18,21))
    # Recess the long shafts behind the top projecting parapet. Clear the crown of each span.
    for i,(x,y,z) in enumerate(g.P):
        if y>10 and y<303 and abs(x)<90 and z< -17.01:
            pull=smooth(-17.01,-42,z)*smooth(11.,18.1,y)*smooth(52,23,abs(x))
            g.P[i]=(x+copysign(2.036*pull,x),y,z)
    g.finish();h.finish();l.finish()
def endwall(col,m):
    g=Geo(col,m['slit'],'光隙 • Vertical core')
    l=Geo(col,m['lit'],'白焰 • Inner channel')
    for side in (-1,1):
        with g.at(scale=(side,1,1)),l.at(scale=(side,1,1)):
            g.box((21,302,-338),(36,11,639),(59,71,84))
            g.box((13,295,-315),(17,7,595),(55,68,75),.7)
            g.box((7,291,-261),(9,8,63),(75,83,90))
            g.box((16,288,-52),(24,6,69),(38,54,69))
            g.box((24,287,-401),(14,11,507),(40,53,60))
            g.box((21,294,-23.),(39,2,3),(94,122,138))
            g.box((3.2,294,-71),(1.3,5,107),(68,83,97))
            g.prism([(1.15,-17),(1.15,-50),(4,-53),(4,-17)],288.3,293,(30,49,67),'Y')
    g.box((0,150,-517),(1760,1950,40),(28,36,39))
    g.box((0,306,-324),(90,8,624),(83,88,98))
    # The luminous inlays follow the new stone baffle on the front face.
    for z in [-30,-53,-99,-184,-253]:
        g.box((0,290,z),(43,9,4),(46,60,77))
        g.prism([(-26,z+7),(-5,z+2.9),(5,z+2.9),(26,z+7),(26,z-6),(6,z-3.3),(-6,z-3.3),(-26,z-6)],280.6,290,(44,56,65),'Y')
    g.finish();l.finish()
    # Central free-standing beam glow
    s=Shader('光井 • 银雾')
    k=s.anim('进入暗区',[(2,.83),(45,.91),(48,.67),(49.03,.22),(50,.142),(52,.042),(54,.045),(56,0),(71,0)])
    mat=s.finish(s.pigment(),s.mul(s.pow(s.facing(),4.31),k,s.inv(s.source('ShaderNodeNewGeometry','Backfacing'))),True)
    glow_geo(col,mat,'光井的薄雾 • Column of mist',[
        ((0,272,-118),55,(69,73,76),(.855,1.26,2.41)),
        ((0,239,-142),84,(89,91,94),(.966,1.02,2.16)),
        ((0,205,-182),74,(71,76,79),(1.13,.78,1.96)),
        ((0,202,-268),92,(111,119,127),(.584,.84,1.7)),
        ((0,161,-241),123,(82,86,88),(.58,.67,1.52)),
        ((0,148,-335),98,(82,91,105),(.729,.90,1.68)),
        ((0,132,-276),93,(81,88,96),(.699,.75,1.69))])
def build_deep(parent,m):
    col=coll('02.1  墙面与管线',parent)
    canyon_walls(col,m)
    bridge_stack(coll('02.2  六道栈桥',parent),m)
    endwall(coll('02.3  光井',parent),m)
    from chancel import detail
    detail(coll('02.10  纵向透光廊与拱肩',parent),m)
    from azure import equipment
    equipment(parent,m)

