// The lookup images come from the evaluated Blender geometry at the published study poses.
const locator=(()=>{
 const switches=els('.pickSwitch'),layer=$('idLayer'),card=$('partInfo'),prompt=$('partPrompt'),feedback=$('copyFeedback');
 const W=2560,H=1440;
 let enabled=false,fixed=false,lastID=0,mask=0,version=0,parts,others,raw,ctx,cache,paint=0,drawn=0,feedbackTimer=0,carry=0,deck=[],mark=0;
 const canRead=typeof DecompressionStream!=='undefined' && typeof Response!=='undefined';
 if(!canRead){for(const sw of switches)sw.hidden=true}
 const align=()=>{layer.style.transform=plate.style.transform};
 function infoLine(text){prompt.textContent=text;visible(prompt,!!text)}
 function hint(){infoLine(matchMedia('(pointer:coarse)').matches?'点选画面中的构件':'移到构件上查看名称，单击固定')}
 function cancel(){
   cancelAnimationFrame(paint);paint=0;lastID=drawn=0;fixed=false;deck=[];
   visible(layer,false);visible(card,false);visible(feedback,false);clearTimeout(feedbackTimer);
   if(enabled)hint();else infoLine('')
 }
 function begin(on=!enabled){
   if(on&&(mode!=='model'||!canRead))return;
   enabled=on;screenEl.classList.toggle('inspect',on);
   switches.forEach(el=>el.setAttribute('aria-pressed',String(on)));
   if(on&&!focused&&screenEl.clientWidth<670&&innerWidth<=920)toggleFull();
   carry=0;reset()
 }
 function byPixel(x,y){
   const b=plate.getBoundingClientRect(),w=Math.min(b.width,b.height*16/9),h=w*9/16;
   const i=Math.floor((x-b.left-(b.width-w)/2)*W/w),j=Math.floor((y-b.top-(b.height-h)/2)*H/h);
   if(!mask||i<0||j<0||i>=W||j>=H||!$('missing').hidden||!$('loading').hidden)return 0;
   return mask.pixels[j*W+i]
 }
 function tint(id){
   paint=0;
   if(!id||!mask||id!==lastID||!enabled)return;
   if(!ctx){layer.width=W;layer.height=H;ctx=layer.getContext('2d');cache=ctx.createImageData(W,H)}
   const {pixels,lo,hi}=mask,bytes=cache.data;
   const a=lo[id],b=hi[id];
   ctx.clearRect(0,0,W,H);
   const total=W*H;
   for(let i=a*W,end=b*W;i<end;i++){
     const off=i*4;
     if(pixels[i]!==id){bytes[off+3]=0;continue}
     const inside=i>W*2&&i<total-W*2&&i%W>=2&&i%W<W-2&&pixels[i-1]===id&&pixels[i+1]===id&&pixels[i-W]===id&&pixels[i+W]===id&&pixels[i-2]===id&&pixels[i+2]===id&&pixels[i-2*W]===id&&pixels[i+2*W]===id;
     bytes[off]=255;bytes[off+1]=inside?184:220;bytes[off+2]=inside?72:142;bytes[off+3]=inside?77:246
   }
   ctx.putImageData(cache,0,0,0,a,W,b-a);
   align();drawn=id;visible(layer,true)
 }
 function select(id,lock,x,y,continuing=false){
   if(!id){if(lastID)cancel();return}
   if(id===lastID&&lock===fixed)return;
   const r=parts[id];lastID=id;fixed=lock;
   infoLine('');visible(card,true);visible(feedback,false);clearTimeout(feedbackTimer);
   const [name,instance,source,sub,verts,faces,rig,group]=r;
   card.classList.toggle('locked',fixed);card.classList.toggle('east',!!x&&x<innerWidth&&x<screenEl.getBoundingClientRect().left+screenEl.clientWidth*.485);
   $('partKind').textContent=instance?'场景 02 · 实例':rig?'场景 02 · 拆装件':'场景 02 · 物体';
   $('partName').textContent=name;$('partCount').textContent=faces.toLocaleString('zh-CN')+' 面';
   let label=rig||instance||group;
   if(fixed&&instance)label=instance+'  ·  '+verts.toLocaleString('zh-CN')+' 顶点';
   if(fixed&&!instance&&!rig&&source&&!name.startsWith('H '))label='原件　'+source;
   $('partDetail').textContent=label;visible($('partDetail'),!!label);
   visible($('unpin'),fixed);visible($('partActions'),fixed);
   visible($('copySource'),!!source&&!rig&&!name.startsWith('H '));
   $('copySource').title='复制场景 01 的名称　'+source;visible($('copyRig'),!!rig);
   if(fixed){
     if(!continuing){
       deck=(others[id]||[]).slice(0,12);
       if(!deck.includes(selected.i))deck.unshift(selected.i)
     }
     visible($('partNext'),deck.length>1);
     $('partIdx').textContent='换角度　'+(deck.indexOf(selected.i)+1)+' / '+deck.length;
     $('partNext').title='查看同一个构件的下一个机位'
   }
   if(drawn!==id){
     cancelAnimationFrame(paint);paint=requestAnimationFrame(()=>tint(id))
   }
 }
 function unselect(){carry=0;cancel()}
 function goAround(){
   if(!fixed||deck.length<2)return;
   const k=deck[(deck.indexOf(selected.i)+1)%deck.length];
   carry=lastID;mark=deck;
   if(query)queryChanged(true);
   showView(views[k-1],true);goTop()
 }
 function hover(e){
   if(!enabled||fixed||start||e.pointerType==='touch'||!mask)return;
   select(byPixel(e.clientX,e.clientY),false,e.clientX,e.clientY)
 }
 function choose(e){
   if(!enabled||!mask)return;
   let id=byPixel(e.clientX,e.clientY);
   if(fixed&&lastID===id)unselect();
   else select(id,true,e.clientX,e.clientY)
 }
 function unpack(bytes){
   const n=bytes.length/4,pixels=new Uint16Array(W*H),hi=new Uint16Array(parts.length),lo=new Uint16Array(parts.length).fill(H);
   if(n!==Math.trunc(n))throw Error('lookup');
   let p=0;
   for(let i=0;i<n;i++){
     const w=bytes[i]+256*bytes[i+n],id=bytes[i+2*n]+256*bytes[i+3*n];
     if(!w||id>=parts.length||w>W)throw Error('bad pixel run');
     const y=Math.floor(p/W);
     if(y<lo[id])lo[id]=y;hi[id]=y+1;
     pixels.fill(id,p,p+w);p+=w
   }
   if(p!==W*H)throw Error('bad image size');
   return {pixels,lo,hi}
 }
 async function reset(){
   const serial=++version,next=carry,viewsOfPart=mark;
   carry=mark=0;mask=0;cancel();
   if(!enabled){
     ctx=cache=null;layer.width=1;layer.height=1;return
   }
   try{
     if(!raw){
       const data=JSON.parse($('partNames').textContent);
       parts=data.parts;others=data.others;
       raw=$('planes').textContent.trim().split(/\s+/)
     }
     align();
     let bin=atob(raw[selected.i-1]);
     let chunk=new Uint8Array(bin.length);
     for(let i=0;i<chunk.length;i++)chunk[i]=bin.charCodeAt(i);
     let stream=new Blob([chunk]).stream().pipeThrough(new DecompressionStream('deflate'));
     const bytes=new Uint8Array(await new Response(stream).arrayBuffer());
     if(serial!==version||!enabled)return;
     mask=unpack(bytes);
     if(next&&mask.hi[next]){
       await plate.decode();
       if(serial!==version||!enabled)return;
       deck=viewsOfPart;select(next,true,0,0,true)
     }
   }catch(err){
     if(serial===version)infoLine('无法读取构件索引，请重新打开图录')
   }
 }
 async function copy(k,kind){
   if(!fixed||!lastID)return;
   const rec=parts[lastID],s=rec[k],versionAtCopy=version;if(!s)return;
   let ok=false;
   try{await navigator.clipboard.writeText(s);ok=true}catch{}
   if(!ok){
     const tmp=document.createElement('textarea');tmp.value=s;
     tmp.readOnly=true;Object.assign(tmp.style,{opacity:0,position:'fixed',top:'0',left:'0'});
     card.append(tmp);tmp.focus({preventScroll:true});tmp.select();
     try{ok=document.execCommand('copy')}catch{}
     tmp.remove()
   }
   if(versionAtCopy!==version||!fixed||parts[lastID]!==rec)return;
   clearTimeout(feedbackTimer);
   feedback.textContent=ok?'已复制'+kind+'，可在 Blender 大纲视图粘贴查找':s;
   visible(feedback,true);
   if(!ok){let range=document.createRange();range.selectNodeContents(feedback);getSelection().removeAllRanges();getSelection().addRange(range)}
   else feedbackTimer=setTimeout(()=>{visible(feedback,false)},2600)
 }
 $('unpin').onclick=unselect;
 $('copyPart').onclick=()=>copy(0,'物体名');$('copySource').onclick=()=>copy(2,'原件名');$('copyRig').onclick=()=>copy(6,'控制名');
 $('partNext').onclick=goAround;
 plate.addEventListener('pointermove',hover);
 plate.addEventListener('pointerleave',()=>{if(enabled&&!fixed&&!start&&lastID)unselect()});
 return {begin,reset,choose,align,get on(){return enabled},get fixed(){return fixed},get key(){return lastID},get ready(){return !!mask},unselect}
})();
