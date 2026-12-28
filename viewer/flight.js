
// Read the native camera and the source-object transforms only on demand.
const flightViewer=(()=>{
 const dialog=$('onBoard'),canvas=$('liveMesh'),stage=$('skyFrame');
 const wait=$('skyBusy'),zoom=$('skyDetail'),copy=$('skyCopy'),label=$('skyName'),slider=$('skySlider'),number=$('skyNumber'),go=$('skyPlay');
 const region=$('skyZone'),styles=els('[data-channel]');
 const zero=[0,0,0];
 let engine=null,motion=null,promise=null,generation=0;
 let frame=1,target=1,playing=false,channel=0,selectedID=0,ch=null,loop=0,schedule=0,showTimer=0,startTime=0,startAt=1;
 let refresh=0,loading=false,task=null,drawn=0,meta=null;
 const packages=new Map(),surfaceCache=new Map();
 function fail(message){
   stop();wait.firstElementChild.textContent=message;visible(wait,true)
 }
 function busy(message){
   wait.firstElementChild.textContent=message||'';visible(wait,!!message)
 }
 function blobArray(src){
   const s=atob(src),bytes=new Uint8Array(s.length);
   for(let i=0;i<s.length;i++)bytes[i]=s.charCodeAt(i);
   return new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer()
 }
 async function unpack([strings,binary,film,mats]){
    let [a,b,c]=await Promise.all([blobArray(strings),blobArray(film),blobArray(mats)]);
    const [objects,states,extra]=JSON.parse(new TextDecoder().decode(a));
    const poses=new Float32Array(expandBytes(new Uint8Array(b),4)),data=new Float32Array(expandBytes(new Uint8Array(c),4));
    if(poses.length!==9720*11)throw Error('摄影机数据不完整');
    let parts=[null];
    const list=objects.map(([name,z,spans,items,matrix,series])=>{
       const shapes=items.map(([g,key,index,kind,local,joint])=>{
         const piece={id:parts.length,name,z,g,key,index,kind,local,joint,shift:zero};
         parts.push(piece);return piece
       });
       return {spans,shapes,matrix,series}
    });
    const ranges=new Array(9721);
    for(const state of states)ranges.fill(state,state[0],state[1]+1);
    return {ranges,list,parts,extra,source:binary,poses,data}
 }
 function getData(){
    if(promise)return promise;
    promise=new Promise((resolve,reject)=>{
       const s=document.createElement('script');let launched=false;
       s.src='assets/motion.js';
       window.moonCamera=(...args)=>{launched=true;resolve(unpack(args))};
       s.onload=s.onerror=()=>{
           if(!launched)reject(Error('请确认 assets/motion.js 与图录保存在一起。'));
           delete window.moonCamera;s.remove()
       };
       document.head.append(s)
    }).catch(e=>{promise=null;throw e});
    return promise
 }
 function cameraPose(f){
   let i=(f-1)*11,v=motion.poses;
   const focus=[v[i],v[i+1],v[i+2]];
   let w=v[i+3],x=v[i+4],y=v[i+5],z=v[i+6],scale=2/(w*w+x*x+y*y+z*z);
   const basis=[
     [1-scale*(y*y+z*z),scale*(x*y+w*z),scale*(x*z-w*y)],
     [scale*(x*y-w*z),1-scale*(x*x+z*z),scale*(y*z+w*x)],
     [scale*(x*z+w*y),scale*(y*z-w*x),1-scale*(x*x+y*y)]
   ];
   return {focus,basis,span:v[i+8]/(2*v[i+7])*9/16,lens:[v[i+9],v[i+10]],pan:[0,0],amount:1,solo:false,slice:0,cutDir:0}
 }
 function combine(m,n){
   const out=new Array(12);
   for(let j=0;j<12;j++){
      const r=j&3,i=j-r;
      out[j]=m[i]*n[r]+m[i+1]*n[4+r]+m[i+2]*n[8+r]+(r===3?m[i+3]:0)
   }
   return out
 }
 function geometry(src,raw,mesh){
   const b=src.local;
   const col=j=>[
     raw[0]*b[j]+raw[1]*b[j+4]+raw[2]*b[j+8],
     raw[4]*b[j]+raw[5]*b[j+4]+raw[6]*b[j+8],
     raw[8]*b[j]+raw[9]*b[j+4]+raw[10]*b[j+8]];
   const cols=[col(0),col(1),col(2)],pos=vecSum(col(3),[raw[3],raw[7],raw[11]]);
   const center=vecSum(vecSum(vecSum(pos,cols[0],mesh.center[0]),cols[1],mesh.center[1]),cols[2],mesh.center[2]);
   const radii=vecSum(vecSum(times3(abs3(cols[0]),mesh.radius[0]),abs3(cols[1]),mesh.radius[1]),abs3(cols[2]),mesh.radius[2]);
   const radius=Math.hypot(...radii);
   return {id:src.id,kind:src.kind,mesh,pos,cols,center,radius}
 }
 /*SURFACE_EXAMINE*/
 function compose(f){
   const view=localOrbit.apply(cameraPose(f)),shown=[],b=view.basis;
   const h=view.span,w=h*16/9,kx=Math.hypot(1,w),ky=Math.hypot(1,h);
   for(const owner of motion.list){
      if(!owner.spans.some(q=>f>=q[0]&&f<=q[1]))continue;
      let m=owner.matrix;
      if(owner.series){
         const t=(f-owner.series[0])*12+owner.series[2];m=motion.data.subarray(t,t+12)
      }
      for(const item of owner.shapes){
         const mesh=surfaceCache.get(item.g+':'+item.index);
         if(!mesh)throw Error('缺少构件网格 '+item.key);
         let ob=owner.series||item.joint?null:item.static;
         if(!ob||ob.mesh!==mesh){
            let t=m;
            if(item.joint){
               const key=item.joint.series;
               const data=key?motion.data.subarray(key[2]+12*(f-key[0]),key[2]+12*(f-key[0]+1)):item.joint.matrix;
               t=combine(m,data)
            }
            ob=geometry(item,t,mesh);
            if(!owner.series&&!item.joint)item.static=ob
         }
         const rel=vecSum(ob.center,view.focus,-1),z=-dotProduct(b[2],rel),r=ob.radius;
         if(z+r<view.lens[0]||z-r>view.lens[1])continue;
         if(Math.abs(dotProduct(b[0],rel))>w*z+r*kx||Math.abs(dotProduct(b[1],rel))>h*z+r*ky)continue;
         shown.push(ob)
      }
   }
   view.shown=shown;view.current=selectedID;view.shade=channel;
   return view
 }
 function size(){
    if(CSS.supports('width','100cqw'))return;
    const w=Math.min(stage.clientWidth,stage.clientHeight*16/9);
    canvas.style.width=w+'px';canvas.style.height=(w*9/16)+'px'
 }
 function identify(id){
    selectedID=id;
    const item=id?motion.parts[id]:null,info=item?sourceParts[item.key]:null;
    const suffix=info&&info[3]?'　/　'+info[3]:'';
    const text=item?item.name+suffix:localOrbit.hint();
    label.textContent=label.title=text;label.classList.toggle('chosen',!!id);
    visible(copy,!!id);visible(zoom,!!id&&!!info);copy.querySelector('span').textContent='复制原名'
 }
 function stamp(f){
    target=Math.max(1,Math.min(9720,Math.round(f)));
    let q=target-1;
    const str=pad(Math.floor(q/3600),2)+':'+pad(Math.floor(q/60)%60,2)+'.'+pad(Math.round(q%60*1000/60));
    slider.value=number.value=target;
    slider.setAttribute('aria-valuetext','第 '+target+' 帧，成片 '+str);
    $('skyClock').textContent=str;$('skyClock').title='成片 '+str+'，场景 01 第 '+target+' 帧';
    let chapter=chapters[0];
    for(const c of chapters){if(c.frame>target)break;chapter=c}
    ch=chapter;region.textContent=chapter.title
 }


 function discard(group){
    const old=packages.get(group);
    if(!old)return;
    engine.release(old.meshes);
    for(let mesh of old.meshes)surfaceCache.delete(group+':'+mesh.index);
    packages.delete(group)
 }
 function clear(){
    localOrbit.clearPose();generation++;task=null;
    stop();cancelAnimationFrame(schedule);clearTimeout(showTimer);
    loading=false;drawn=0;metadata(null);
    engine?.clear();packages.clear();surfaceCache.clear();
    if(motion)for(const ob of motion.list)for(const item of ob.shapes)item.static=null
 }
 function metadata(view){meta=view}
 function draw(cheap=false){
    if(!dialog.open||!motion||!engine||loading)return;
    try{
      size();const view=compose(frame);
      if(selectedID&&!view.shown.some(o=>o.id===selectedID)){identify(0);view.current=0}
      engine.draw(view,cheap);metadata(view);drawn=frame
    }catch(e){console.error(e);fail(e.message)}
 }
 function request(quick=false){
    clearTimeout(showTimer);cancelAnimationFrame(schedule);
    schedule=requestAnimationFrame(()=>{schedule=0;draw(quick)});
    if(quick&&!playing)showTimer=setTimeout(()=>request(),190)
 }
 async function prepare(){
   const version=generation;
   if(!dialog.open||!motion||!engine)return;
   if(task)return;
   const owner=task={};
   try{
     while(version===generation&&dialog.open){
       const state=motion.ranges[target],needed=state[2];
       let missing=needed.filter(n=>!packages.has(n));
       if(!missing.length)break;
       loading=true;
       const keep=new Set(needed);
       // Release GPU storage for the rooms outside the current shot.
       for(const key of [...packages.keys()])if(!keep.has(key))discard(key);
       busy('正在载入模型　'+(needed.length-missing.length)+' / '+needed.length);
       for(let j=0;j<missing.length;j+=3){
          const q=missing.slice(j,j+3);
          const records=await Promise.all(q.map(async n=>{
             const group=n===200?motion.extra:bundles[n-1],bytes=n===200?motion.source:await readAssembly(n);
             if(version!==generation)return;
             const item=await decodeParts(group,bytes);
             return {group,meshes:item.meshes}
          }));
          if(version!==generation||!dialog.open)return;
          for(const card of records){
             const k=card.group.id;engine.load(card,true);
             packages.set(k,card);
             for(const mesh of card.meshes)surfaceCache.set(k+':'+mesh.index,mesh)
          }
          if(motion.ranges[target]!==state)break;
          busy('正在载入模型　'+(needed.length-missing.length+j+q.length)+' / '+needed.length)
       }
     }
     if(version!==generation||!dialog.open)return;
     const wasLoading=loading;
     loading=false;busy('');
     frame=target;request(playing||refresh>performance.now());
     if(playing&&wasLoading){startTime=performance.now();startAt=frame}
   }catch(e){
     if(version===generation){console.error(e);fail(e.message||'无法载入构件')}
   }finally{if(task===owner)task=null}
 }
 function stop(){
   cancelAnimationFrame(loop);loop=0;playing=false;
   go.innerHTML=icon('play');go.setAttribute('aria-label','播放运镜');go.title='播放运镜　空格'
 }
 function seek(f,faster=false){
   if(!Number.isFinite(f))return;
   if(localOrbit.active){localOrbit.clearPose();if(!selectedID)identify(0)}
   stop();stamp(f);refresh=faster?performance.now()+108:0;
   prepare()
 }
 function play(){
   if(playing){stop();request();return}
   if(!motion||!engine)return;
   if(localOrbit.active)localOrbit.restore();
   if(target>9719)seek(1);
   playing=true;startTime=performance.now();startAt=target;
   go.innerHTML=icon('pausePath');go.setAttribute('aria-label','暂停运镜');go.title='暂停运镜　空格';
   function tick(t){
     if(!playing||!dialog.open)return;
     if(!loading){
        const to=Math.min(9720,startAt+Math.floor(Math.max(0,t-startTime)*.060));
        if(to!==target){stamp(to);prepare()}
        if(to===9720){stop();request();return}
     }
     loop=requestAnimationFrame(tick)
   }
   loop=requestAnimationFrame(tick)
 }
 async function open(f){
    if(dialog.open)return;
    movie.pause();clear();const version=generation;
    identify(0);stamp(f);frame=target;
    dialog.showModal();size();
    busy('正在读取摄影机和建筑数据…');
    try{
       if(!engine)engine=createPainter(canvas);
       motion=await getData();
       if(version!==generation||!dialog.open)return;
       await prepare()
    }catch(e){if(version===generation)fail(e.message||'无法读取摄影机信息')}
 }


 $('openFlight').onclick=()=>open(nowFrame());
 $('skyBack').onclick=()=>{dialog.close();resumeView=null;openFilm((target-1)/60,false)};
 $('skyQuit').onclick=()=>dialog.close();
 dialog.addEventListener('close',clear);
 dialog.addEventListener('keydown',e=>{
    if(e.metaKey||e.altKey||e.ctrlKey||e.target===number)return;
    const a=e.key.toLowerCase();
    if(a==='arrowleft'||a==='arrowright')seek(target+(a==='arrowleft'?-1:1)*(e.shiftKey?60:1),e.repeat);
    else if(a==='0'){localOrbit.restore()}
    else if(a===' '){if(!e.repeat)play()}
    else if(a==='pageup'||a==='pagedown'){
       let q=ch.index+(a==='pageup'?-1:1);
       seek(chapters[(q+chapters.length)%chapters.length].frame)
    }else if(a==='home'||a==='end')seek(a==='home'?1:9720);
    else return;
    e.preventDefault()
 });
 // Surface inspection handlers are installed once for the canvas.
 canvas.addEventListener('webglcontextlost',e=>{
   e.preventDefault();engine=null;clear();if(dialog.open)fail('三维显示已中断，关闭后可重新打开。')
 });
 window.addEventListener('resize',()=>{if(dialog.open){size();request()}});
 go.onclick=play;
 $('skyPrev').onclick=()=>seek(target-1);
 $('skyNext').onclick=()=>seek(target+1);
 slider.oninput=()=>seek(Number(slider.value),true);
 number.onfocus=()=>{stop();number.select()};
 number.onchange=()=>{if(number.value)seek(Number(number.value));else number.value=target};
 number.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();number.blur();canvas.focus({preventScroll:true})}};
 styles.forEach(b=>{b.onclick=()=>{
    channel=Number(b.dataset.channel);
    for(let key of styles)key.setAttribute('aria-pressed',String(b===key));
    request()
 }});
 copy.onclick=async()=>{
    if(!selectedID)return;const ss=motion.parts[selectedID];
    const msg=ss.name;let ok=false;
    try{await navigator.clipboard.writeText(msg);ok=true}catch{}
    if(!ok){
       const f=document.createElement('textarea');dialog.append(f);
       f.style.cssText='position:fixed;top:0;opacity:0';f.readOnly=true;f.value=msg;f.select();
       try{ok=document.execCommand('copy')}catch{}f.remove()
    }
    if(!dialog.open||motion.parts[selectedID]!==ss)return;
    copy.querySelector('span').textContent=ok?'已复制':'请手动复制';
    if(!ok){const r=document.createRange();r.selectNodeContents(label);getSelection().removeAllRanges();getSelection().addRange(r)}
 };
 zoom.onclick=()=>{
   if(!selectedID)return;
   const k=motion.parts[selectedID].key;
   dialog.close();viewer.open(k,0)
 };
 return {open,seek,get ready(){return dialog.open&&wait.hidden&&!task&&!loading&&!!drawn&&drawn===target&&!schedule},get current(){return target},
 get selectedID(){return selectedID},get loaded(){return packages.size},get status(){return engine?.status},get playing(){return playing},get triangles(){return meta?.shown.reduce((s,v)=>s+v.mesh.nt,0)},get count(){return meta?.shown.length},get data(){return motion},cameraPose,localOrbit,get activeView(){return meta}}
})();

