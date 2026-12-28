
// Display the sampled Blender camera poses in the current model view without changing the film.
const pathLayer=(()=>{
 const canvas=$('pathInk'),ctl=$('pathMode'),row=$('pathControls'),range=$('pathFrame'),timeLabel=$('pathTime'),button=$('toFilm'),playBtn=$('followPath');
 const ctx=canvas.getContext('2d');
 let data=null,active=false,clock=0,frame=-1,n=0,config=null,projected=null;
 function stop(){
    cancelAnimationFrame(clock);clock=0;
    playBtn.innerHTML=icon('play');playBtn.setAttribute('aria-label','播放轨迹');playBtn.title='播放轨迹'
 }
 function measure(){
   const p=canvas.parentElement,w=p.clientWidth,h=p.clientHeight;
   const d=Math.min(2,Math.max(1,devicePixelRatio||1));
   const tw=Math.max(1,Math.round(w*d)),th=Math.max(1,Math.round(h*d));
   if(tw!==canvas.width||th!==canvas.height){canvas.width=tw;canvas.height=th}
   ctx.setTransform(d,0,0,d,0,0);
   return [w,h]
 }
 function update(t,refresh=true){
    if(!data)return;
    const [a,b]=data;
    frame=Math.max(a,Math.min(b,Math.round(t)));
    range.value=frame;
    const f=frame-1;
    const stamp=pad(Math.floor(f/3600),2)+':'+pad(Math.floor(f/60)%60,2)+'.'+pad(Math.round(f%60*1000/60));
    timeLabel.textContent=stamp;timeLabel.title='场景 01　第 '+frame+' 帧';
    range.setAttribute('aria-valuetext','第 '+frame+' 帧，成片 '+stamp);
    button.title='从成片 '+stamp+' 播放';
    if(refresh)paint()
 }
 function choose(room,frameHint){
    stop();visible(ctl,!!room);
    const next=room?modelCatalog.travel[room]:null;
    if(next===data)return;
    projected=null;
    if(!next)enable(false);
    data=next;
    if(!data)return;
    const [a,b]=data;range.min=a;range.max=b;n=b-a+1;
    update((frameHint>=a-270&&frameHint<=b+270)?frameHint:Math.round(a+(b-a)*.35),false)
 }
 function paint(){
   if(!projected||!active||!data||!config)return;
   const [a,b,line]=data,[w,h]=measure(),inView=frame-a;
   const {axes,unit}=config;
   function route(i,j,color,weight){
     ctx.lineCap='round';ctx.lineJoin='round';ctx.strokeStyle=color;ctx.lineWidth=weight;
     ctx.beginPath();ctx.moveTo(...projected[i]);
     for(let q=i+1;q<=j;q++)ctx.lineTo(...projected[q]);
     ctx.stroke()
   }
   function circle(x,y,r,fill,stroke,dim=1){
     ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.fillStyle=fill;ctx.fill();ctx.lineWidth=dim;ctx.strokeStyle=stroke;ctx.stroke()
   }
   ctx.clearRect(0,0,w,h);
   route(0,n-1,'rgba(6,12,20,.79)',5.1);
   route(0,n-1,'#94d6ef',2.25);
   route(0,inView,'#ffd281',2.45);
   for(const i of [0,n-1])circle(...projected[i],3.2,i===0?'#ffd281':'#94d6ef','#111d29',1.5);
   const [x,y]=projected[inView],dir=line[inView].slice(3);
   const dx=dotProduct(dir,axes[0]),dy=-dotProduct(dir,axes[1]);
   let len=Math.hypot(dx,dy);
   if(len>.05){
      const angle=Math.atan2(dy,dx),s=Math.min(43,Math.max(26,Math.min(w,h)*.066));
      ctx.save();ctx.translate(x,y);ctx.rotate(angle);
      ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(s,-s*.395);ctx.lineTo(s*.86,0);ctx.lineTo(s,s*.395);
      ctx.closePath();ctx.fillStyle='#ffe0a567';ctx.fill();ctx.lineWidth=1.45;ctx.strokeStyle='#ffe6b4';ctx.stroke();ctx.restore()
   }
   circle(x,y,7.3,'#162332','#fff0d1',1.7);circle(x,y,3.1,'#ffd183','#ffd183');
   if(x<0||y<0||x>w||y>h){
     const sx=Math.max(13,Math.min(w-13,x)),sy=Math.max(13,Math.min(h-13,y));
     circle(sx,sy,5,'#ffd183','#172636',1.5)
   }
 }
 function redraw(axes,focus,span,pan){
    if(!active||!data)return;
    const [w,h]=measure();if(!(w*h>0))return;
    const unit=h/(2*span),ox=(1+pan[0])*.5*w,oy=(1-pan[1])*.5*h;
    config={axes,focus,unit};
    projected=data[2].map(q=>{
      const d=vecSum(q,focus,-1);
      return [ox+unit*dotProduct(d,axes[0]),oy-unit*dotProduct(d,axes[1])]
    });
    paint()
 }
 function enable(yes){
   stop();active=!!data&&!!yes;
   visible(canvas,active);visible(row,active);ctl.setAttribute('aria-pressed',String(active));
   const box=$('modStage');box.classList.toggle('hasPath',active);
   if(!active){config=projected=null;canvas.width=canvas.height=1}
 }
 function animate(){
   if(!data||!active)return;
   if(clock){stop();return}
   const [a,b]=data,t0=performance.now(),initial=frame>=b?a:frame;
   playBtn.innerHTML=icon('pausePath');playBtn.setAttribute('aria-label','暂停轨迹');playBtn.title='暂停轨迹';
   function show(t){
      if(!data||!active){stop();return}
      update(initial+(t-t0)*.06);
      if(frame<b)clock=requestAnimationFrame(show);else stop()
   }
   clock=requestAnimationFrame(show)
 }
 function midpoint(){
   const lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];
   for(let q of data[2])for(let i=0;i<3;i++){lo[i]=Math.min(lo[i],q[i]);hi[i]=Math.max(hi[i],q[i])}
   return {center:times3(vecSum(lo,hi),.5),radius:times3(vecSum(hi,lo,-1),.5)}
 }
 function attach(change,reframe,film){
   ctl.onclick=()=>{enable(!active);change()};
   range.oninput=()=>{stop();update(Number(range.value))};
   playBtn.onclick=animate;
   $('framePath').onclick=()=>{if(data)reframe(midpoint())};
   button.onclick=()=>{stop();if(data)film(frame)}
 }
 return {redraw,choose,attach,stop,enable,get active(){return active},get frame(){return frame}}
})();

