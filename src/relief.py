"""Contact shading of the model, independent of shots and of the floating light meshes."""
import bpy
from core import *
# Range in Blender world units. Corners retain the ambient colour of each district.
CASES=[('南门',1.891,.539),('风口街',2.363,.634),('星港下层',2.318,.576),('日晷',2.67,.691),('观测塔',1.361,.499),('环炉',2.37,.55),('远港青钢',3.1,.51),('02 • 星港',8.02,.641),('03 • 峡壁',5.19,.617),('04 • 石拱',2.9,.657),('白垩',5.32,.65),
       ('泊船厅',2.78,.681),('冷墙',2.38,.529),('巨门',4.,.481),('塔井',1.063,.677),
       ('悬空货箱',.33,.662),('烧结铜',1.46,.743),('通风口',.981,.632),('天窗',1.778,.41),
       ('石英与青钢',1.149,.663),('轴塔',1.637,.58),('风口塔',1.246,.488),('升降台',.794,.587),
       ('银顶',1.22,.524),('冷霜',1.816,.621),('月华',.591,.663),('深灰玄石',1.133,.53),('逆光',3.251,.677),
       ('白阶',.761,.73),('肩墙',3.13,.421),('城心翼墙',1.786,.576)]
def attach(m,d,w,sample=2,mult=1.):
    mt=m.node_tree; n=mt.nodes
    e=next(nd for nd in n if nd.type=='EMISSION')
    if n.get('Ambient relief'):return
    f=e.inputs['Strength']
    x,y=e.location
    def make(t,name,xx,yy):
        node=n.new('ShaderNode'+t);node.name=name;node.label=name;node.location=(x+xx,y+yy);return node
    a=make('AmbientOcclusion','Ambient relief',-643,-264)
    a.inputs['Distance'].default_value=d
    a.samples=sample;a.only_local=False
    w=min(.918,w*mult)
    f0=make('Math','Retained sky light',-417,-271);f0.operation='MULTIPLY_ADD'
    mt.links.new(a.outputs['AO'],f0.inputs[0])
    f0.inputs[1].default_value=w;f0.inputs[2].default_value=1.-w
    g=make('Math','Contact shading',-206,-267);g.operation='MULTIPLY'
    if f.links:mt.links.new(f.links[0].from_socket,g.inputs[0])
    else:g.inputs[0].default_value=f.default_value
    mt.links.new(f0.outputs[0],g.inputs[1])
    mt.links.new(g.outputs[0],f)
    if m.name.startswith(('03 • 峡壁','04 • 石拱')):
        # Scatter from the air column remains unaffected by crevices in the stone.
        s=Shader.__new__(Shader)
        s.mat=m;s.nodes=n;s.nt=mt;s.world=False;s._cache={};s.time_nodes={}
        s.out=next(nd for nd in n if nd.type=='OUTPUT_MATERIAL')
        front=s.anim('Immersion',[(2,0),(53.2,0),(54.45,.157),(55.064,.621),(55.58,.922),(56.024,.99),(58.442,.968),(60.,.936),(61.57,.968),(62.99,.811),(65.,.451),(67.16,.114),(68.72,.069),(71,.048)])
        d=s.dist()
        z=s.split(s.pos())[2]
        far=s.smooth(d,42.3,134)
        strength=s.mul(front,s.add(s.mul(.62,s.smooth(d,35.,131.45)),s.mul(.38,s.smooth(d,22.3,93))))
        illuminate=s.mix((53,54,49),(91,90,87),far)
        nearfix=s.anim('Occlusion of the sky',[(2,1),(53.45,1),(54.83,.69),(55.66,.477),(57,.544),(58.39,.619),(59.86,.848),(60.64,.867),(61.33,1),(66.,1)])
        under=s.lerp(nearfix,1,s.smooth(d,89,150))
        under=s.lerp(under,1,s.mul(s.smooth(d,37.2,19),s.smooth(z,-185,-174)))
        truecolor=s.scale(e.inputs[0].links[0].from_socket,s.mul(g.outputs[0],under))
        c=s.mix(truecolor,s.linear_rgb(illuminate),strength)
        # The arch remains outlined against the mist. Only its underside is in
        # sharp shadow, the two back courses still receive a little up-light.
        x,y,z=s.split(s.pos());ax=s.abs(x)
        delay=s.anim('Dawn under the arch',[(2,0.),(50.4,0.),(52,.13),(53.47,.41),(54.,.56),(54.58,.98),(55.,1.),(55.53,.715),(56.07,.19),(56.88,.03),(57.61,0.)])
        if m.name.startswith('03 • 峡壁'):
            depth=s.mul(s.smooth(d,22,97),s.smooth(z,-97,-176))
            limit=s.mul(s.smooth(ax,13.2,25.8),s.smooth(y,174,129))
            # Wide shaft above, cool detail at the gallery edges.
            curve=s.mul(delay,depth,s.add(.113,s.mul(.587,limit)))
            c=s.scale(c,s.sub(1.,curve))
            sky=s.anim('Reflected sky in the far run',[(2,0.),(47.2,0.),(49,.347),(51,1.),(52.57,.948),(53.38,.61),(54.33,.437),(55.26,0.)])
            tops=s.mul(sky,s.smooth(y,94,155),s.smooth(ax,23.1,15.23),s.smooth(z,-154,-203),s.smooth(z,-318,-243))
            c=s.mix(c,s.linear_rgb((81,88,94)),s.mul(.792,tops))
        else:
            cut=s.mul(s.smooth(y,25.,46.),s.smooth(y,132.,99.),s.smooth(d,53.,97.))
            footing=s.smooth(s.split(s.norm())[2],.915,.34)
            dim=s.anim('Shade beneath the stone ribs',[(2,0.),(52.6,.0),(53.55,.395),(54.41,.657),(54.71,.558),(55.19,.317),(55.74,.229),(56.32,.117),(57.11,0.)])
            c=s.scale(c,s.sub(1.,s.mul(cut,dim,s.add(.693,s.mul(.374,footing)))))
        s.put(e,0,c)
        mt.links.remove(f.links[0]);f.default_value=1.
        s.organize()
    if m.name.startswith('白垩'):
        # Weighted air light above the two lower bridges. Keep the far edges visible
        # even in the small seams between the roof girders.
        s=Shader.__new__(Shader)
        s.mat=m;s.nodes=n;s.nt=mt;s.world=False;s._cache={};s.time_nodes={}
        s.out=next(nd for nd in n if nd.type=='OUTPUT_MATERIAL')
        v=s.source('ShaderNodeTexCoord','Object')
        x,y,z=s.split(v)
        far=s.smooth(x,8.54,15.216)
        end=s.smooth(y,1.997,4.342)
        ceiling=s.smooth(z,3.04,4.312)
        lower=s.smooth(z,-.321,-3.296)
        gulf=s.smooth(y,1.12,3.96)
        light=s.mix((145,144,147),(123,123,124),gulf)
        light=s.mix(light,(165,165,162),ceiling)
        light=s.mix(light,(117,117,119),s.mul(lower,end))
        weight=s.mul(s.smooth(y,7.871,6.132),s.smooth(y,-6.132,-2.44),s.add(.094,s.mul(.623,far)),s.smooth(x,6.986,10.778))
        b=s.mul(s.smooth(y,6.46,10.115),s.smooth(z,-1.581,-4.438),s.smooth(z,-12.862,-9.108),s.smooth(x,4.749,2.043))
        well=s.mix((56,57,60),(96,94,93),s.smooth(y,6.191,11.447))
        c=s.scale(e.inputs[0].links[0].from_socket,g.outputs[0])
        c=s.mix(c,s.linear_rgb(light),weight)
        c=s.mix(c,s.linear_rgb(well),s.mul(b,.591))
        shadow=s.mul(s.smooth(z,-1.295,-3.31),s.smooth(z,-10.451,-8.39),s.smooth(y,4.096,5.374),s.smooth(y,9.2,7.026),s.smooth(x,3.513,1.63))
        c=s.mix(c,s.linear_rgb((46,48,50)),s.mul(shadow,.581))
        air=s.mul(s.smooth(y,7.82,12.961),s.smooth(x,3.716,1.195))
        c=s.mix(c,s.linear_rgb((82,91,104)),s.mul(.198,air))
        shaft=s.mul(s.smooth(x,8.421,6.487),s.smooth(z,1.824,3.174),s.smooth(y,4.27,5.49),s.smooth(y,8.355,6.65),s.smooth(x,2.71,3.148))
        c=s.mix(c,s.linear_rgb((66,52,52)),s.mul(.263,shaft))
        s.put(e,0,c)
        mt.links.remove(f.links[0]);f.default_value=1.
        s.organize()
    if m.name.startswith('泊船厅'):
        s=Shader.__new__(Shader)
        s.mat=m;s.nodes=n;s.nt=mt;s.world=False;s._cache={};s.time_nodes={}
        s.out=next(nd for nd in n if nd.type=='OUTPUT_MATERIAL')
        front=s.anim('Haze in the landing',[(2,0),(53.2,0),(54.45,.154),(55.588,.891),(56.27,.994),(59.44,.986),(61.77,.951),(63.16,.842),(65.06,.616),(67.17,.361),(68.16,.219),(69.72,.041),(71,0)])
        d=s.dist()
        fog=s.mul(front,s.smooth(d,17.9,115))
        c=s.scale(e.inputs[0].links[0].from_socket,g.outputs[0])
        c=s.mix(c,s.linear_rgb((84,83,82)),fog)
        s.put(e,0,c)
        mt.links.remove(f.links[0]);f.default_value=1.
        s.organize()
def use(sample=2,mult=1.):
    print('AO materials',flush=True)
    for m in list(bpy.data.materials):
        if not m.node_tree:continue
        spec=next(((d,w) for name,d,w in CASES if m.name.startswith(name)),None)
        if spec is None:continue
        attach(m,*spec,sample,mult)
    print('AO shadow settings',flush=True)
    ignore=set(m for m in list(bpy.data.materials) if m.node_tree and (any(n.type=='BSDF_TRANSPARENT' for n in m.node_tree.nodes) or m.name.startswith(('星屑','晶体','鎏银嵌字'))))
    for o in list(bpy.data.objects):
        if o.type=='MESH' and o.active_material and o.active_material.node_tree:
            m=o.active_material
            if m in ignore:
                o.visible_shadow=False
if __name__=='__main__':use()

