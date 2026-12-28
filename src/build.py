import os,sys,importlib,time
from pathlib import Path
T=time.time()
root=Path(__file__).resolve().parent
if str(root) not in sys.path:sys.path.insert(0,str(root))
for module in ['core','atmosphere','outside','deep','effects','drones','passage','vaults','interior','blue','shaft','turn','ignition','dais','finale','lastgate','utility','lighting','relief','millwork','lapidary','skyline','citadel','crown','foundry','streets','azure','meridian','gatehouse','revival','shoreline','moulding','quayside','aether','junction','transom','arches','northquay','chancel']:
    sys.modules.pop(module,None)
from core import *
from atmosphere import *
def line(s):print(f'[{time.time()-T:.2f}] {s}',flush=True)
def main():
    if not bpy.app.background or bpy.data.filepath:
        raise RuntimeError('Run with blender --background --factory-startup --python src/build.py in an empty session.')
    WORK.mkdir(parents=True,exist_ok=True)
    destination=WORK/'Moonflight_base.blend'
    if destination.exists():
        raise FileExistsError(f'Please move the previous model first: {destination}')
    cleardata()
    devices()
    compositor()
    sky()
    rig=coll('00  ╱  飞行镜头   •   Camera')
    cam=camera(rig)
    plot_file(cam,'path_a.csv')
    line('camera')
    outer=coll('01  ╱  终月环港   •   Outer bastion')
    m=atmosphere_a(outer)
    line('shaders')
    from outside import build_outer
    build_outer(outer,m)
    line('outer')
    from deep import build_deep
    well=coll('02  ╱  星渊   •   The dive')
    build_deep(well,m)
    line('deep')
    from effects import build_effects
    eff=coll('03  ╱  游光   •   Orbital weather')
    build_effects(eff,m)
    line('effects')
    from drones import Freighters
    # Collections used by all instanced cargo loads are kept unlinked from the master collection.
    library=bpy.data.collections.new('模型库   •   Freighters')
    library.use_fake_user=True
    drones=Freighters(library,m)
    line('drone library')
    plot_file(cam,'path_b.csv')
    from passage import build_passage
    port=coll('04  ╱  囚笼栈桥   •   West canal')
    build_passage(port,m,drones)
    line('west canal')
    from utility import retire
    for k in [outer,well,eff]:retire(k,85.05)
    from vaults import build_vault
    city=coll('05  ╱  雾中高架   •   City of bridges')
    build_vault(city,m,cam)
    line('viaduct')
    from interior import build_duct
    stairs=coll('06  ╱  炽金长廊   •   The furnace')
    build_duct(stairs,m,cam)
    line('furnace')
    from blue import build_east
    east=coll('07  ╱  月光井   •   East bridge')
    coldlib=bpy.data.collections.new('模型库   •   East cargo')
    coldlib.use_fake_user=True
    scouts=Freighters(coldlib,m.copy(),True)
    build_east(east,m,cam,scouts)
    line('east')
    from shaft import build_shaft
    shaft=coll('08  ╱  升空   •   The lift')
    build_shaft(shaft,m,cam,scouts)
    line('shaft')
    from turn import build_turn
    elbow=coll('09  ╱  折返廊   •   Upper gallery')
    build_turn(elbow,m,cam,scouts)
    line('upper gallery')
    from dais import build_hall
    hall=coll('10  ╱  中枢殿   •   Sentinel')
    build_hall(hall,m,cam)
    line('dais')
    from finale import build_court
    court=coll('11  ╱  苍穹飞瀑   •   The inner court')
    build_court(court,m,cam)
    line('curtain wall')
    from lastgate import build_gate
    gate=coll('12  ╱  光之门   •   The broken stair')
    build_gate(gate,m,cam)
    line('the last gate')
    from relief import use
    use(1,.842)
    line('ambient relief')
    compose_save(destination,fr(24))
if __name__=='__main__':main()
