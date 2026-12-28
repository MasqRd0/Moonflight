"""Modelling tools for the inner halls and their light effects."""
from core import *
from atmosphere import glow_geo,mineral,directional
def field_root(col,name,base=(0,0,0),rot=0,adjust=1):
    ob=root_empty(col,name,base,-radians(rot))
    ob.scale=rgb(adjust)
    return ob
def adopt(col,ob):
    for child in list(col.all_objects):
        if child!=ob and child.parent is None:child.parent=ob
def visible_group(col,t0,t1):
    # Snapshot Blender's collection iterator before changing evaluated visibility.
    for ob in list(col.all_objects):
        if ob.type=='EMPTY' and ob.instance_type!='COLLECTION':continue
        if not any(f.data_path=='hide_render' for f in curves(ob)):show_for(ob,t0,t1)
def set_env(col,mat,name,items,alpha=None,low=20,high=10):
    h=Geo(col,mat,name)
    for p,r,c,scale in items:h.orb(p,r,c,low,high,scale)
    ob=h.finish(True)
    if alpha:
        for t,k in alpha:key(ob,'color',t,(1,1,1,k))
    return ob
def shutter(col,mat,name,path,depth1,depth2,base,hue,axis='Y',layers=None):
    g=Geo(col,mat,name,base)
    if not layers:layers=[(0,0,hue)]
    for k,del_,c in layers:
        g.prism(shrink(path,k),depth1,depth2+del_,c,axis)
    return g.finish()
def clip_path(names):
    return np.vstack([np.loadtxt(SRC/name,delimiter=',',ndmin=2) for name in names])
def pose_at(path,t):
    row=np.array([np.interp(t,path[:,0],a) for a in path.T])
    return Vector(row[1:4]),aim(*row[4:7]),row[7]
def shot_point(path,t,u,v,depth):
    cen,q,f=pose_at(path,t)
    return cen+q@Vector(((u-768)/f,(432-v)/f,-1))*depth
def streaks(col,m,path,events):
    for i,(t,x0,y0,x1,y1,width,dep,speed,c) in enumerate(events):
        cen,q,f=pose_at(path,t)
        p0=shot_point(path,t,x0,y0,dep); p1=shot_point(path,t,x1,y1,dep*1.17)
        delta=p1-p0
        g=Geo(col,m['add'],'飞火 • Streak %02d'%(i+1));h=Geo(col,m['glow'],'星辉 • Scatter %02d'%(i+1))
        w=width*dep/f
        g.rod((0,0,0),delta,w,c,w*.04,8)
        g.rod((0,0,0),delta*.58,w*.38,tint(c,1.56),w*.023,8)
        h.orb((0,0,0),min(1,w*5),tint(c,.31),12,7)
        with h.at(delta*.44,mat=delta.to_track_quat('Z','Y').to_matrix()):
            h.orb((0,0,0),1,tint(c,.29),16,8,(w*5,w*5,delta.length*.7))
        for ob in [g.finish(),h.finish(True)]:
            for dt,k in [(-1.7,.0),(-.72,.47),(-.25,.87),(0,1),(.34,.94),(.79,.49),(1.54,.0)]:
                key(ob,'location',t+dt*speed,p0-delta*dt*1.7)
                key(ob,'scale',t+dt*speed,(.75+.25*k,)*3)
                key(ob,'color',t+dt*speed,(1,1,1,k))
            show_for(ob,t-1.7*speed,t+1.54*speed);linear(ob)
def long_dust(col,m,name,boxes,seed=1):
    from effects import dust
    pts=[];h=[]
    r=random.Random(seed)
    for mid,axis,spread,count,scale in boxes:
        p0=Vector(mid);dr=Vector(axis)
        for i in range(count):
            k=r.uniform(-.5,.5)
            p=p0+dr*k+Vector([r.gauss(0.,spread) for j in range(3)])
            rr=r.uniform(.009,.070)*scale
            c=tint(r.choice([(55,156,255),(72,136,230),(97,237,207),(239,221,136),(72,208,228)]),r.uniform(.23,1.05))
            pts.append((*p,rr,c))
            if i%4==1:h.append((p,17*rr,tint(c,.28),(1,1,1)))
    g=dust(col,m,name+' • Ice motes',pts)
    glow=set_env(col,m['glow'],name+' • Fine glow',h,low=9,high=5) if h else None
    return [o for o in [g,glow] if o]


def retire(col,t):
    # Do not disturb existing windows of activity, e.g. sparks that die out earlier.
    for ob in list(col.all_objects):
        if ob.type=='EMPTY' and ob.instance_type!='COLLECTION':continue
        named=next((fc for fc in curves(ob) if fc.data_path=='hide_render'),None)
        if named and named.evaluate(fr(t)-1)>.5:
            continue
        if named:
            # A previous end marker must not reactivate a retired set.
            for i in reversed(range(len(named.keyframe_points))):
                if named.keyframe_points[i].co.x>=fr(t)-1:
                    named.keyframe_points.remove(named.keyframe_points[i],fast=True)
            named.update()
        key(ob,'hide_render',t-1/60,False)
        key(ob,'hide_render',t,True)

