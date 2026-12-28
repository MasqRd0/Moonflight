# Moonflight | geometry and material tools for Blender
import bpy, math, os, sys, time, random, json, csv
import numpy as np
from math import *
from mathutils import Vector, Matrix, Euler, Quaternion
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
SRC=ROOT/'src'
WORK=ROOT/'work'
OUT=ROOT/'output'
rng=random.Random(10584)
rand=rng.uniform
pick=rng.choice
T0=2.0
FPS=60
END=9720
S=bpy.context.scene
def fr(t):return round((t-T0)*FPS)+1
def rgb(c):
    if isinstance(c,str):return tuple(int(c[i:i+2],16) for i in range(0,6,2))
    if isinstance(c,(int,float)):return (c,c,c)
    return c
def lin(c):
    return tuple(((max(0,x)/255+.055)/1.055)**2.4 if x>10.31 else max(0,x)/3294.6 for x in rgb(c))
def tint(c,k):return tuple(x*k for x in rgb(c))
def plus(c,d):return tuple(x+y for x,y in zip(rgb(c),rgb(d)))
def mix(c,d,k):return tuple(x*(1-k)+y*k for x,y in zip(rgb(c),rgb(d)))
def clamp(x,lo=0,hi=1):return min(hi,max(lo,x))
def smooth(a,b,x):
    s=clamp((x-a)/(b-a))
    return s*s*(3-2*s)
def lerp(a,b,t):return a+(b-a)*t
def enum(owner,attr,value):
    try:setattr(owner,attr,value)
    except TypeError as e:raise RuntimeError(f'{attr}, {value}, {e}')
def coll(name,parent=None):
    c=bpy.data.collections.new(name)
    (parent if parent is not None else S.collection).children.link(c)
    return c
def cleardata():
    if bpy.context.object and bpy.context.object.mode!='OBJECT':bpy.ops.object.mode_set(mode='OBJECT')
    for obj in list(bpy.data.objects):bpy.data.objects.remove(obj,do_unlink=True)
    for c in list(bpy.data.collections):bpy.data.collections.remove(c)
    for a in list(bpy.data.actions):bpy.data.actions.remove(a)
    for m in list(bpy.data.materials):bpy.data.materials.remove(m)
    for n in list(bpy.data.node_groups):bpy.data.node_groups.remove(n)
    for w in list(bpy.data.worlds):bpy.data.worlds.remove(w)
    for txt in list(bpy.data.texts):bpy.data.texts.remove(txt)
    bpy.data.orphans_purge(do_recursive=True)
    S.timeline_markers.clear()
    S.name='月背基地  •  Moonflight'
    S.frame_start=1; S.frame_end=END; S.frame_set(1)
    S.render.fps=FPS; S.render.fps_base=1; S.render.resolution_x=3840; S.render.resolution_y=2160; S.render.resolution_percentage=100
    enum(S.render,'engine','CYCLES')
    enum(S.cycles,'device','GPU')
    S.cycles.samples=16; S.cycles.preview_samples=12
    S.cycles.use_denoising=False; S.cycles.use_preview_denoising=False
    S.cycles.max_bounces=0
    # Several overlapping luminous envelopes at the apse can occupy over thirty
    # transparent ray segments. The lower harbour uses the original 32 segments.
    S.animation_data_clear()
    for frame,n in ((1,64),(fr(49.),64),(fr(49.)+1,32)):
        S.cycles.transparent_max_bounces=n
        S.cycles.min_transparent_bounces=n
        S.keyframe_insert(data_path='cycles.transparent_max_bounces',frame=frame,group='Sky and shafts')
        S.keyframe_insert(data_path='cycles.min_transparent_bounces',frame=frame,group='Sky and shafts')
    S.frame_set(1)
    S.cycles.use_adaptive_sampling=False
    S.cycles.use_animated_seed=False
    S.cycles.use_light_tree=False
    S.render.use_persistent_data=True; S.render.film_transparent=False
    S.render.dither_intensity=.63
    enum(S.view_settings,'view_transform','Standard')
    enum(S.view_settings,'look','None')
    S.view_settings.exposure=0; S.view_settings.gamma=1
    S.render.use_compositing=True; enum(S.render,'compositor_device','GPU')
    enum(S.render.image_settings,'media_type','VIDEO');enum(S.render.image_settings,'file_format','FFMPEG'); enum(S.render.ffmpeg,'format','MPEG4')
    enum(S.render.ffmpeg,'codec','H264');enum(S.render.ffmpeg,'constant_rate_factor','CUSTOM')
    S.render.ffmpeg.custom_constant_rate_factor=14; S.render.ffmpeg.gopsize=60; S.render.ffmpeg.use_max_b_frames=True; S.render.ffmpeg.max_b_frames=3
    enum(S.render.ffmpeg,'audio_codec','NONE'); S.render.filepath='//Moonflight_render'
    bpy.context.preferences.filepaths.save_version=0
def devices():
    cy=bpy.context.preferences.addons['cycles'].preferences
    cy.refresh_devices()
    mode=next((api for api in ['OPTIX','CUDA','HIP','METAL','ONEAPI'] if any(d.type==api for d in cy.devices)),None)
    if mode is None:
        enum(S.cycles,'device','CPU');return
    cy.compute_device_type=mode
    for d in cy.devices:d.use=d.type==mode
    enum(S.cycles,'device','GPU')
def compositor():
    nt=bpy.data.node_groups.new('月光 • Diffusion','CompositorNodeTree')
    S.compositing_node_group=nt
    nt.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    layer=nt.nodes.new('CompositorNodeRLayers');layer.location=(-460,0)
    out=nt.nodes.new('NodeGroupOutput');out.location=(400,0)
    g=nt.nodes.new('CompositorNodeGlare');g.location=(-130,0);g.width=260
    for n,v in [('Type','Bloom'),('Quality','Medium'),('Threshold',.24),('Smoothness',.2),('Size',.65),('Strength',.39),('Saturation',1.03),('Clamp',True),('Maximum',9.)]:
        g.inputs[n].default_value=v
    nt.links.new(layer.outputs[0],g.inputs[0]);nt.links.new(g.outputs[0],out.inputs[0])
def key(obj,prop,t,val):
    setattr(obj,prop,val);obj.keyframe_insert(data_path=prop,frame=fr(t))
def curves(owner):
    if owner.animation_data and owner.animation_data.action:
        for layer in owner.animation_data.action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    yield from bag.fcurves
def linear(owner):
    for fc in curves(owner):
        for kp in fc.keyframe_points:kp.interpolation='LINEAR'
def show_for(obj,t0,t1):
    if t0>2:
        key(obj,'hide_render',t0-1/FPS,True);key(obj,'hide_render',t0,False)
    if t1<164:
        key(obj,'hide_render',t1-1/FPS,False);key(obj,'hide_render',t1,True)
def camera(collection):
    cam=bpy.data.cameras.new('主镜头 • 36 mm gate')
    o=bpy.data.objects.new('01 │ Flight camera • 00:02 – 02:44',cam)
    collection.objects.link(o);S.camera=o
    cam.sensor_width=36;cam.sensor_fit='HORIZONTAL';cam.clip_start=.055;cam.clip_end=3600
    o.rotation_mode='QUATERNION'
    cam.passepartout_alpha=1.0
    return o
def aim(yaw,pitch,roll):
    # X right / +Y north / Z up. Positive yaw swings right, positive bank tips the horizon CCW.
    return Quaternion((0,0,1),-radians(yaw)) @ Quaternion((1,0,0),radians(90+pitch)) @ Quaternion((0,0,1),-radians(roll))
def plot_camera(o,rows,base=(0,0,0),rot=0):
    a=Matrix.Rotation(-radians(rot),3,'Z');B=Vector(base)
    prev=o.rotation_quaternion.copy()
    for row in rows:
        t,x,y,z,yaw,pitch,roll,f=row
        q=aim(yaw+rot,pitch,roll)
        if q.dot(prev)<0:q.negate()
        key(o,'location',t,a@Vector((x,y,z))+B);key(o,'rotation_quaternion',t,q);key(o.data,'lens',t,f*36/1536)
        prev=q
def plot_file(o,name,base=(0,0,0),rot=0):
    plot_camera(o,np.loadtxt(SRC/name,delimiter=',',ndmin=2),base,rot)
def compose_save(path,start=1):
    S.frame_set(start)
    bpy.context.view_layer.objects.active=S.camera
    for o in bpy.context.selected_objects:o.select_set(False)
    for scr in bpy.data.screens:
        for area in scr.areas:
            if area.type=='VIEW_3D':
                v=area.spaces.active;v.clip_end=8000;v.clip_start=.08
                v.overlay.show_overlays=False
                v.shading.color_type='VERTEX';v.shading.light='FLAT'
                v.region_3d.view_perspective='CAMERA'
                v.region_3d.view_camera_zoom=14
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=False)
    print('Saved',path,len(bpy.data.objects),'objects',sum(len(m.polygons) for m in bpy.data.meshes),'faces',flush=True)
# Compact node builder, works on named socket identifiers and groups columns by dependency depth.
class Shader:
    def __init__(self,name,world=False):
        self.mat=bpy.data.worlds.new(name) if world else bpy.data.materials.new(name)
        if world:S.world=self.mat
        self.mat.use_nodes=True
        self.nt=self.mat.node_tree
        self.nt.nodes.clear()
        self.nodes=self.nt.nodes
        self.world=world
        self.out=self.node('ShaderNodeOutputWorld' if world else 'ShaderNodeOutputMaterial')
        self.time_nodes={}
        self._cache={}
    def node(self,typ,label=''):
        n=self.nodes.new(typ)
        if label:n.label=label
        return n
    def put(self,n,k,x):
        a=n.inputs[k]
        if isinstance(x,bpy.types.NodeSocket):self.nt.links.new(x,a)
        elif a.type=='RGBA':a.default_value=(*rgb(x)[:3],1.)
        elif a.type=='VECTOR':a.default_value=rgb(x)
        else:a.default_value=x
        return n
    def source(self,typ,output=0):
        if typ not in self._cache:self._cache[typ]=self.node(typ)
        return self._cache[typ].outputs[output]
    def attr(self,name,out='Color'):
        n=self.node('ShaderNodeAttribute',name)
        n.attribute_name=name
        return n.outputs[out]
    def val(self,v,name=''):
        n=self.node('ShaderNodeValue',name)
        n.outputs[0].default_value=v
        return n.outputs[0]
    def anim(self,name,points):
        if name in self.time_nodes:return self.time_nodes[name]
        v=self.val(points[0][1],name)
        for t,x in points:key(v,'default_value',t,x)
        self.time_nodes[name]=v
        return v
    def m(self,op,*args,cl=False):
        n=self.node('ShaderNodeMath');n.operation=op;n.use_clamp=cl
        for i,x in enumerate(args):self.put(n,i,x)
        return n.outputs[0]
    def v(self,op,*args):
        n=self.node('ShaderNodeVectorMath');n.operation=op
        for i,x in enumerate(args):self.put(n,3 if (op=='SCALE' and i==1) else i,x)
        return n.outputs[1 if op in ('LENGTH','DISTANCE','DOT_PRODUCT') else 0]
    def add(self,*args):
        a=args[0]
        for b in args[1:]:a=self.m('ADD',a,b)
        return a
    def sub(self,a,b):return self.m('SUBTRACT',a,b)
    def mul(self,*args):
        a=args[0]
        for b in args[1:]:a=self.m('MULTIPLY',a,b)
        return a
    def abs(self,x):return self.m('ABSOLUTE',x)
    def sat(self,x):return self.m('MULTIPLY',x,1,cl=True)
    def inv(self,x):return self.sub(1,x)
    def div(self,a,b):return self.m('DIVIDE',a,b)
    def pow(self,x,p):return self.m('POWER',x,p)
    def sq(self,x):return self.mul(x,x)
    def ramp(self,x,a,b):return self.m('MULTIPLY_ADD',x,1/(b-a),-a/(b-a),cl=True)
    def smooth(self,x,a,b):
        t=self.ramp(x,a,b)
        return self.mul(t,t,self.m('MULTIPLY_ADD',t,-2,3))
    def gauss(self,x,c,w):
        k=self.m('MULTIPLY_ADD',x,1/w,-c/w)
        return self.m('EXPONENT',self.mul(self.sq(k),-1))
    def addv(self,*args):
        a=args[0]
        for b in args[1:]:a=self.v('ADD',a,b)
        return a
    def subv(self,a,b):return self.v('SUBTRACT',a,b)
    def scale(self,a,b):return self.v('SCALE',a,b)
    def mult(self,a,b):return self.v('MULTIPLY',a,b)
    def lerp(self,a,b,x):return self.add(a,self.mul(self.sub(b,a),x))
    def mix(self,a,b,x):return self.addv(a,self.scale(self.subv(b,a),x))
    def split(self,x):
        n=self.node('ShaderNodeSeparateXYZ');self.put(n,0,x);return tuple(n.outputs)
    def xyz(self,*args):
        n=self.node('ShaderNodeCombineXYZ')
        for i,x in enumerate(args):self.put(n,i,x)
        return n.outputs[0]
    def noise(self,vec,scale,detail=3,rough=.55,dist=0):
        n=self.node('ShaderNodeTexNoise')
        for key,val in [('Vector',vec),('Scale',scale),('Detail',detail),('Roughness',rough),('Distortion',dist)]:self.put(n,key,val)
        return n.outputs[0]
    def fac(self,x,low,high):return self.m('MULTIPLY_ADD',x,high-low,low)
    def pos(self):return self.source('ShaderNodeNewGeometry','Position')
    def norm(self):return self.source('ShaderNodeNewGeometry','Normal')
    def eye(self):return self.source('ShaderNodeNewGeometry','Incoming')
    def dist(self):return self.source('ShaderNodeCameraData','View Distance')
    def cam(self):return self.addv(self.pos(),self.scale(self.eye(),self.dist()))
    def facing(self):return self.abs(self.v('DOT_PRODUCT',self.eye(),self.norm()))
    def pigment(self):return self.scale(self.attr('Pigment'),255.)
    def linear_rgb(self,c):
        # A near-exact transfer curve, retaining values above the display white point.
        return self.v('POWER',self.v('MAXIMUM',self.addv(self.scale(c,1/269.025),.0521327),0.),2.4)
    def finish(self,c,gain=1.,additive=False,raw=False,alpha=None):
        e=self.node('ShaderNodeBackground' if self.world else 'ShaderNodeEmission')
        self.put(e,0,c if raw else self.linear_rgb(c));self.put(e,1,gain)
        end=e.outputs[0]
        if additive or alpha is not None:
            trans=self.node('ShaderNodeBsdfTransparent')
            if alpha is not None:
                self.put(trans,0,self.inv(alpha))
            add=self.node('ShaderNodeAddShader')
            self.put(add,0,trans.outputs[0]);self.put(add,1,end);end=add.outputs[0]
        self.put(self.out,0,end);self.organize()
        if not self.world:
            try:self.mat.cycles.emission_sampling='NONE'
            except Exception:pass
        return self.mat
    def organize(self):
        dag={n:[] for n in self.nodes}
        for l in self.nt.links:dag[l.to_node].append(l.from_node)
        levels={}
        def visit(n,lv):
            if levels.get(n,-1)>=lv:return
            levels[n]=lv
            for p in dag[n]:visit(p,lv+1)
        visit(self.out,0)
        slots={}
        for n in self.nodes:
            lv=levels.get(n,0);y=slots.get(lv,0)
            n.location=(420-245*lv,y)
            slots[lv]=y-(430 if n.type in ('TEX_NOISE','NEW_GEOMETRY') else 260)
        for n in self.nodes:
            lv=levels.get(n,0)
            n.location.y-=slots[lv]*.5


from contextlib import contextmanager
from array import array
from itertools import repeat
class Geo:
    def __init__(self,collection,mat,name,origin=(0,0,0),rot=0,base=None):
        self.c=collection;self.mat=mat;self.name=name
        self.P=[];self.F=[];self.C=array('f')
        self.T=Matrix.Identity(4)
        self.origin=Vector(origin);self.rot=rot;self.base=base
        self.obj=None;self.cuts=[]
    @contextmanager
    def at(self,p=(0,0,0),a=0,scale=(1,1,1),axis='Z',mat=None):
        save=self.T
        transform=Matrix.Translation(p) @ (Matrix.Rotation(a,4,axis) if mat is None else mat.to_4x4()) @ Matrix.Diagonal((*rgb(scale),1.))
        self.T=save@transform
        try:yield self
        finally:self.T=save
    def geom(self,P,F,C,mode='const'):
        start=len(self.P);M=self.T
        self.P.extend(tuple(M@Vector(p)) for p in P)
        self.F.extend(tuple(i+start for i in f) for f in F)
        if mode=='const':
            a,b,c=rgb(C)
            self.C.extend(array('f',[a/255,b/255,c/255,1.])*sum(map(len,F)))
        elif mode=='faces':
            for fc,col in zip(F,C):
                a,b,c=rgb(col); self.C.extend(array('f',[a/255,b/255,c/255,1.])*len(fc))
        elif mode=='points':
            arr=[array('f',[x/255 for x in rgb(c)]+[1.]) for c in C]
            for fc in F:
                for i in fc:self.C.extend(arr[i])
    def face(self,P,c):
        if len(P)>=3:self.geom(P,[list(range(len(P)))],c)
    def gradient(self,P,C):self.geom(P,[list(range(len(P)))],C,'points')
    def box(self,p,d,c,b=0,edge=None):
        x,y,z=p;w,h,r=[abs(t)*.5 for t in d];b=min(b,w*.96,h*.96,r*.96)
        if b<=0:
            P=[(x+i*w,y+j*h,z+k*r) for k in (-1,1) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
            self.geom(P,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c)
        else:
            edge=c if edge is None else edge
            P=[];F=[];C=[]
            for k in [-1,1]:
                P.extend([(x+i*(w-b),y+j*(h-b),z+k*r) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]])
                P.extend([(x+i,y+j,z+k*(r-b)) for i,j in octrect(w,h,b)])
            F=[(3,2,1,0),(12,13,14,15)];C=[c,c]
            for i in range(4):
                j=(i+1)%4; u=4+2*i;v=4+2*j
                F.extend([(i,j,u+1,u),(i,u,4+(2*i-1)%8),(12+i,12+u,13+u,12+j),(12+i,16+(2*i-1)%8,12+u),
                          (u,u+1,u+13,u+12),(u+1,v,v+12,u+13)])
                C.extend([edge,edge,edge,edge,c,edge])
            self.geom(P,F,C,'faces')
    def beam(self,p,q,w,h,c,b=0,edge=None):
        p=Vector(p);q=Vector(q);d=q-p
        if d.length<.00001:return
        rot=d.to_track_quat('Y','Z').to_matrix()
        with self.at((p+q)*.5,mat=rot):self.box((0,0,0),(w,d.length,h),c,b,edge)
    def loft(self,rings,c,closed=True,caps=True,mode='const'):
        k=len(rings);m=len(rings[0]);P=[];F=[]
        for ring in rings:P.extend(ring)
        for i in range(k-1):
            for j in range(m if closed else m-1):
                a=i*m+j;b=i*m+(j+1)%m
                F.append((a,b,b+m,a+m))
        if caps:
            F.extend([tuple(reversed(range(m))),tuple(range((k-1)*m,k*m))])
        self.geom(P,F,c,mode)
    def prism(self,path,low,high,c,axis='Z',end=None):
        def ring(poly,h):
            if axis=='Z':return [(x,y,h) for x,y in poly]
            if axis=='Y':return [(x,h,z) for x,z in poly]
            return [(h,y,z) for y,z in poly]
        self.loft([ring(path,low),ring(path if end is None else end,high)],c)
    def panel(self,path,low,high,c,axis='Z',inset=.07,trim=None):
        poly=shrink(path,inset)
        self.prism(path,low,high,c if trim is None else trim,axis)
        shift=min(.035,abs(low-high)*.14)*(1 if high>low else -1)
        self.prism(poly,high,high+shift,c,axis)
    def tapered(self,layers,c):
        rings=[]
        for x,y,z,w,h,b in layers:
            rings.append([(x+i,y+j,z) for i,j in octrect(w*.5,h*.5,b)])
        self.loft(rings,c)
    def cyl(self,p,r,h,c,n=24,r2=None,axis='Z',phase=0):
        x,y,z=p;t=h*.5
        if axis!='Z':
            with self.at(p,pi/2,axis='X' if axis=='Y' else 'Y'):
                self.cyl((0,0,0),r,h,c,n,r2,phase=phase)
            return
        self.loft([[(x+rr*cos(2*pi*i/n+phase),y+rr*sin(2*pi*i/n+phase),z+dz) for i in range(n)]
                       for dz,rr in [(-t,r),(t,r if r2 is None else r2)]],c)
    def orb(self,p,r,c,n=24,k=12,scale=(1,1,1)):
        x,y,z=p;rx,ry,rz=[j*r for j in scale]
        self.loft([[(x+rx*cos(a)*cos(2*pi*i/n),y+ry*cos(a)*sin(2*pi*i/n),z+rz*sin(a)) for i in range(n)]
                       for a in np.linspace(-pi/2+.002,pi/2-.002,k+1)],c)
    def arc(self,p,profile,c,n=48,a=0,b=2*pi,closed=True,caps=None,mode='const'):
        x,y,z=p
        rings=[[(x+r*cos(t),y+r*sin(t),z+h) for r,h in profile] for t in np.linspace(a,b,n+1)]
        if caps is None:caps=closed and b-a<2*pi-.0001
        self.loft(rings,c,closed,caps,mode)
    def ring(self,p,r,w,h,c,n=48,a=0,b=2*pi):
        self.arc(p,[(r-w*.5,-h*.5),(r+w*.5,-h*.5),(r+w*.5,h*.5),(r-w*.5,h*.5)],c,n,a,b)
    def torus(self,p,r,w,c,n=48,k=10,a=0,b=2*pi):
        self.arc(p,[(r+w*cos(2*pi*i/k),w*sin(2*pi*i/k)) for i in range(k)],c,n,a,b)
    def rod(self,p,q,r,c,r2=None,n=8):
        p=Vector(p);q=Vector(q);d=q-p
        if d.length<.0001:return
        with self.at((p+q)*.5,mat=d.to_track_quat('Z','Y').to_matrix()):
            self.cyl((0,0,0),r,d.length,c,n,r2)
    def path(self,ps,r,c,n=6,loop=False):
        for i in range(len(ps) if loop else len(ps)-1):
            self.rod(ps[i],ps[(i+1)%len(ps)],r,c,n=n)
    def strip(self,path1,path2,c):
        self.loft([path1,path2],c,False,False)
    def part(self,label):
        """Mark the beginning of a selectable assembly within the current transform stack."""
        if not self.cuts and self.F:self.cuts.append((0,0,0,self.name))
        self.cuts.append((len(self.P),len(self.F),len(self.C),label))
    def finish(self,smooth=False):
        if len(self.F)==0:return
        if self.cuts:
            mark=self.cuts+[(len(self.P),len(self.F),len(self.C),None)]
            emitted=[]
            for (p,f,c,name),(p1,f1,c1,_) in zip(mark,mark[1:]):
                if f1<=f:continue
                part=Geo(self.c,self.mat,name,self.origin,self.rot,self.base)
                part.P=self.P[p:p1]
                part.F=[tuple(i-p for i in poly) for poly in self.F[f:f1]]
                part.C=self.C[c:c1]
                part.obj=part.finish(smooth)
                part.obj['component_family']=self.name
                emitted.append(part.obj)
            self.P.clear();self.F.clear();self.C=array('f');self.cuts.clear()
            self.obj=emitted[0]
            return self.obj
        m=bpy.data.meshes.new(self.name)
        m.from_pydata(self.P,[],self.F,shade_flat=not smooth)
        ca=m.color_attributes.new(name='Pigment',type='FLOAT_COLOR',domain='CORNER')
        ca.data.foreach_set('color',self.C)
        m.color_attributes.active_color=ca
        m.materials.append(self.mat)
        ob=bpy.data.objects.new(self.name,m);self.c.objects.link(ob)
        ob.location=self.origin;ob.rotation_euler.z=self.rot
        if self.base is not None:ob.parent=self.base
        self.obj=ob;self.P.clear();self.F.clear();self.C=array('f')
        return ob
def shrink(path,k,center=None):
    if center is None:center=tuple(sum(v)/len(path) for v in zip(*path))
    x,y=center
    return [(lerp(i,x,k),lerp(j,y,k)) for i,j in path]
def octrect(w,h,b):
    b=min(b,w*.995,h*.995)
    return [(-w+b,-h),(w-b,-h),(w,-h+b),(w,h-b),(w-b,h),(-w+b,h),(-w,h-b),(-w,-h+b)]
def point2(o,r,a):return (o[0]+r*cos(a),o[1]+r*sin(a))
def copy_geo(obj,name,p,rot=0,scale=1,col=None):
    cp=obj.copy();cp.name=name;cp.location=p;cp.scale=rgb(scale);cp.rotation_euler.z=rot
    (col if col is not None else obj.users_collection[0]).objects.link(cp)
    return cp
def root_empty(c,name,p=(0,0,0),r=0):
    o=bpy.data.objects.new(name,None);c.objects.link(o);o.location=p;o.rotation_euler.z=r;o.empty_display_size=2
    return o
def solid_material(name,color):
    s=Shader(name);return s.finish(rgb(color))
def basic_shader(name,additive=False,gain=1):
    s=Shader(name);return s.finish(s.pigment(),gain,additive)

