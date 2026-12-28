// Surface-based orbit of the exact paused shot. The recorded camera remains immutable.
const localOrbit=(()=>{
 const contacts=new Map(),reset=$('skyRestore');
 let state=null,gesture=null,previous=null;
 const sizeIsTouch=()=>matchMedia('(pointer:coarse)').matches||innerWidth<631;
 function vectorAt(a,x,y){
   const b=canvas.getBoundingClientRect(),dx=(x-b.x)/b.width*2-1,dy=1-(y-b.y)/b.height*2;
   return vecSum(vecSum(times3(a.basis[2],-1),a.basis[0],dx*a.span*16/9),a.basis[1],dy*a.span)
 }
 const distOnSurface=(x,y)=>meta&&engine&&!loading?engine.distanceAt(x,y,meta.lens):0;
 function pickRange(view,x,y){
   let d=distOnSurface(x,y);
   if(d>0)return d;
   if(state)return state.range;
   const b=canvas.getBoundingClientRect();
   for(const u of [.5,.33,.67]){
     d=distOnSurface(b.x+b.width*u,b.y+b.height*.5);
     if(d>0)return d
   }
   return Math.max(.2,view.lens[0]*22)
 }
 function gestureAt(x,y){
   const view=state||cameraPose(target);
   const d=pickRange(view,x,y);
   return {basis:view.basis.map(x=>x.slice()),focus:view.focus.slice(),span:view.span,
     pivot:vecSum(view.focus,vectorAt(view,x,y),d),range:d,lens:view.lens.slice(),x,y}
 }
 function setView(p,quick=true){
    const pose=cameraPose(target);
    p.lens=[Math.max(.00006,Math.min(pose.lens[0],p.range*.0013)),pose.lens[1]];
    state=p;visible(reset,true);
    if(!selectedID)identify(0);
    request(quick)
 }
 function apply(view){
   if(state){
      view.focus=state.focus.slice();view.basis=state.basis.map(b=>b.slice());view.lens=state.lens.slice()
   }
   return view
 }
 function clearPose(){
   state=null;gesture=null;previous=null;
   for(const id of contacts.keys())if(canvas.hasPointerCapture(id))canvas.releasePointerCapture(id);
   contacts.clear();visible(reset,false);canvas.classList.remove('tracking')
 }
 function restore(){
   clearPose();if(!selectedID)identify(0);
   canvas.focus({preventScroll:true});request()
 }
 function rotate(a,dir,angle){
   const c=Math.cos(angle),s=Math.sin(angle);
   return vecSum(vecSum(times3(a,c),cross3(dir,a),s),dir,dotProduct(dir,a)*(1.-c))
 }
 function orbit(g,x,y){
   const scale=2.77/Math.max(canvas.clientHeight,1);
   const turn=a=>rotate(rotate(a,g.basis[0],(y-g.y)*scale),g.basis[1],(x-g.x)*scale);
   const v=vecSum(g.focus,g.pivot,-1);
   setView({focus:vecSum(g.pivot,turn(v)),basis:g.basis.map(turn),range:g.range,span:g.span})
 }
 function place(g,x,y,factor){
   const range=Math.max(.00065,Math.min(2300,g.range*factor));
   setView({focus:vecSum(g.pivot,vectorAt(g,x,y),-range),basis:g.basis,span:g.span,range})
 }
 function hands(){
   const [a,b]=contacts.values();
   return {x:(a.x+b.x)*.5,y:(a.y+b.y)*.5,sep:Math.max(3,Math.hypot(b.x-a.x,b.y-a.y))}
 }
 function grab(e){
    if(!drawn||loading||!engine||!motion||drawn!==target||e.button>2||contacts.size>=2)return;
    e.preventDefault();canvas.focus({preventScroll:true});
    stop();canvas.setPointerCapture(e.pointerId);
    contacts.set(e.pointerId,{x:e.clientX,y:e.clientY});
    if(contacts.size===2){
       const h=hands();
       gesture={...gestureAt(h.x,h.y),scale:h.sep,moved:true,pan:true}
    }else{
       gesture={x:e.clientX,y:e.clientY,pan:e.shiftKey||e.button!==0,moved:false,button:e.button}
    }
 }
 function move(e){
    if(!gesture||!contacts.has(e.pointerId))return;
    const x=e.clientX,y=e.clientY;
    contacts.set(e.pointerId,{x,y});
    if(contacts.size===2){
       const h=hands();place(gesture,h.x,h.y,gesture.scale/h.sep);return
    }
    if(!gesture.moved){
       if(Math.hypot(x-gesture.x,y-gesture.y)<(e.pointerType==='touch'?7:4))return;
       gesture={...gesture,...gestureAt(gesture.x,gesture.y),moved:true};
       canvas.classList.add('tracking')
    }
    if(gesture.pan)place(gesture,x,y,1);
    else orbit(gesture,x,y)
 }
 function drop(e){
   if(!gesture||!contacts.has(e.pointerId))return;
   contacts.delete(e.pointerId);
   if(contacts.size){
      const [at]=contacts.values();
      gesture={...gestureAt(at.x,at.y),pan:true,moved:true};return
   }
   canvas.classList.remove('tracking');
   if(e.type==='pointerup'&&!gesture.moved&&gesture.button===0&&!loading&&engine&&drawn===target){
      const id=engine.read(e.clientX,e.clientY);identify(id===selectedID?0:id)
   }
   gesture=null;request()
 }
 function wheel(e){
    if(loading||!drawn||!engine||!motion||drawn!==target||contacts.size||e.ctrlKey)return;
    e.preventDefault();stop();
    const x=e.clientX,y=e.clientY,t=performance.now();
    if(!previous||previous.f!==target||Math.hypot(previous.x-x,previous.y-y)>5||t-previous.t>250){
      previous={...gestureAt(x,y),f:target,unit:0}
    }
    previous.t=t;
    previous.unit=Math.max(-6,Math.min(6,previous.unit+Math.max(-.72,Math.min(.72,e.deltaY*[.00164,.035,.453][e.deltaMode]))));
    place(previous,x,y,Math.exp(previous.unit))
 }
 canvas.addEventListener('pointerdown',e=>{previous=null;grab(e)});
 canvas.addEventListener('pointermove',move);
 for(const name of ['pointerup','pointercancel','lostpointercapture'])canvas.addEventListener(name,drop);
 canvas.addEventListener('contextmenu',e=>e.preventDefault());
 canvas.addEventListener('wheel',wheel,{passive:false});
 reset.onclick=restore;
 dialog.addEventListener('cancel',e=>{if(state){e.preventDefault();restore()}});
 function hint(){
    if(state)return sizeIsTouch()?'双指平移或缩放，轻触可选构件':'右键拖动平移，按 0 回到原机位';
    return sizeIsTouch()?'点选构件，单指环视，双指移动或缩放':'点选构件可查原名，拖动环视，滚轮缩放'
 }
 return {apply,clearPose,restore,hint,distOnSurface,get active(){return state!==null}}
})();
