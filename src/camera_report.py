"""Export evaluated animation data for the active, unparented camera in the opened file."""
from pathlib import Path
import bpy,math,sys,csv
import numpy as np
from mathutils import Quaternion
def fcurves(block):
    ad=block.animation_data
    for layer in ad.action.layers:
        for st in layer.strips:
            for cb in st.channelbags:
                if cb.slot!=ad.action_slot: continue
                for c in cb.fcurves:yield c
def sample(scene):
    cam=scene.camera
    assert cam.parent is None and len(cam.constraints)==0
    fc={(c.data_path,c.array_index):c for obj in (cam,cam.data) for c in fcurves(obj)}
    cols=[('location',k) for k in range(3)]+[('rotation_quaternion',k) for k in range(4)]+[('lens',0)]
    keys=[fc[k] for k in cols]
    table=[]
    for n in range(1,9721):
        pose=[c.evaluate(n) for c in keys]
        q=Quaternion(pose[3:7])
        assert q.magnitude>0.99, (n,q)
        q.normalize()
        table.append([n,(n-1)/60,(n-1)/60+2,*pose[:3],*q,pose[7],cam.data.sensor_width,2*math.degrees(math.atan(.5*cam.data.sensor_width/pose[7]))])
    out=np.array(table,'float64')
    # Check the evaluated matrix at transitions as well as samples far apart on a continuous shot.
    frame=scene.frame_current
    for n in (1,277,680,1321,2760,2761,3897,5081,5400,5401,5622,6422,7680,8050,8860,9172,9173,9174,9389,9390,9719,9720):
        scene.frame_set(n)
        dc=cam.evaluated_get(bpy.context.evaluated_depsgraph_get())
        p,q,_=dc.matrix_world.decompose()
        assert np.linalg.norm(np.array(p)-out[n-1,3:6])<.0001
        assert abs(abs(np.dot(q,out[n-1,6:10]))-1)<.00002
        assert abs(dc.data.lens-out[n-1,10])<.0001
    scene.frame_set(frame)
    return out
def export(file):
    res=sample(bpy.context.scene)
    np.savetxt(file,res,fmt=['%d','%.8f','%.8f']+['%.10f']*10,delimiter=',',header="frame,output_s,source_s,cam_x,cam_y,cam_z,quat_w,quat_x,quat_y,quat_z,lens_mm,sensor_width_mm,horizontal_fov_deg",comments='')
    print('Camera',len(res),'samples verified and written',file,flush=True)
if __name__=='__main__':
    if '--' not in sys.argv or sys.argv.index('--') != len(sys.argv)-2:
        raise SystemExit('Usage: blender -b output/Moonflight.blend -P src/camera_report.py -- output.csv')
    out=Path(sys.argv[-1]).resolve()
    if out.suffix.lower()!='.csv' or out.exists():
        raise ValueError('Please specify a new CSV path.')
    out.parent.mkdir(exist_ok=True,parents=True)
    export(out)
