
// Lazy-loaded local geometry. Original positions and triangulation are preserved.
const modelCatalog=JSON.parse($('meshManifest').textContent);
const partCatalog=JSON.parse($('partNames').textContent);
const sourceParts=partCatalog.parts;
const numberText=x=>Number(x).toLocaleString('zh-CN');
const entries=Array.from({length:sourceParts.length},()=>0);
const bundles=modelCatalog.groups.map(([id,name,parts,triangles,shots])=>{
  const zone=name.slice(2,3),title=name.slice(name.indexOf('·')+1).trim();
  const group={id,name,zone,title,parts,triangles,shots};
  for(let key of parts){entries[key]=group}
  return group
});
const fileReads=new Map();
window.moonModel=(k,blob)=>{if(fileReads.has(k))fileReads.get(k).receive(blob)};
function readAssembly(k){
 if(fileReads.has(k))return fileReads.get(k).promise;
 const e=document.createElement('script');
 const packet={};
 packet.promise=new Promise((resolve,reject)=>{
   packet.receive=blob=>{resolve(blob);packet.ok=true};
   e.onload=e.onerror=()=>{
      if(!packet.ok)reject(Error('找不到构件文件 '+pad(k)+'.js。请把 assets 文件夹和图录保存在一起。'));
      fileReads.delete(k);e.remove()
   };
 });
 fileReads.set(k,packet);
 e.src='assets/model/'+pad(k)+'.js';document.head.append(e);
 return packet.promise
}
const vecSum=(a,b,t=1)=>[a[0]+b[0]*t,a[1]+b[1]*t,a[2]+b[2]*t];
const dotProduct=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const times3=(a,f)=>[a[0]*f,a[1]*f,a[2]*f];
const cross3=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const abs3=a=>a.map(Math.abs);
const point3=(rows,p)=>rows.map(v=>dotProduct(v,p));
function expandBytes(a,size){
 const b=new Uint8Array(a.length);
 const n=a.length/size;
 for(let i=0;i<size;i++){const k=i*n;for(let j=0;j<n;j++)b[j*size+i]=a[k+j]}
 return b.buffer
}
async function decodeParts(group,source){
  let s=atob(source),file=new Uint8Array(s.length);
  for(let i=0;i<file.length;i++)file[i]=s.charCodeAt(i);
  const dec=new Blob([file]).stream().pipeThrough(new DecompressionStream('deflate'));
  const packet=await new Response(dec).arrayBuffer();
  const head=new Uint32Array(packet,0,4);
  if(head[0]!==0x4d4f4f4e||head[1]!==group.id||head[2]!==group.parts.length||head[3]>head[2])throw Error('构件索引与图录版本不一致。');
  let k=16;
  let members=[],meshes=[],triangleCount=0;
  for(let i=0;i<head[2];i++){
    const [id,index,kind]=new Uint32Array(packet,k,4);k+=16;
    let m=new Float64Array(packet,k,15);k+=120;
    const pos=[m[3],m[7],m[11]],shift=[m[12],m[13],m[14]];
    const rows=[[m[0],m[1],m[2]],[m[4],m[5],m[6]],[m[8],m[9],m[10]]];
    const cols=[[m[0],m[4],m[8]],[m[1],m[5],m[9]],[m[2],m[6],m[10]]];
    if(id!==group.parts[i]||index>=head[3])throw Error('构件数据不完整。');
    members.push({id,index,kind,pos,rows,cols,shift})
  }
  const get=(len,size)=>{let b=new Uint8Array(packet,k,len);k+=len;return expandBytes(b,size)};
  for(let j=0;j<head[3];j++){
    const [nv,nt,smooth,meshIndex]=new Uint32Array(packet,k,4);k+=16;
    if(!nv||!nt||nv>1000000||nt>1000000||(smooth&&smooth!==nv))throw Error('网格记录异常。');
    const pts=new Float32Array(get(nv*12,4)),index=new Uint32Array(get(nt*12,4)),color=new Uint16Array(get(nt*18,6));
    const bits=new Uint8Array(packet,k,nt);k+=nt;
    const norms=smooth?new Int16Array(get(smooth*6,6)):null;
    k=(k+3)&~3;
    let lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];
    for(let i=0;i<pts.length;i+=3){
     for(let b=0;b<3;b++){
       const x=pts[i+b];if(x<lo[b])lo[b]=x;if(x>hi[b])hi[b]=x
     }
    }
    const count=3*nt;
    const pos=new Float32Array(3*count),ink=new Uint16Array(4*count),normal=norms?new Int16Array(3*count):null;
    for(let i=0,id=0;i<count;i++){
      id=(id+index[i])>>>0;
      if(id>=nv)throw Error('三角面索引异常。');
      const a=i*3,b=id*3;
      pos[a]=pts[b];pos[a+1]=pts[b+1];pos[a+2]=pts[b+2];
      ink[i*4]=color[a];ink[i*4+1]=color[a+1];ink[i*4+2]=color[a+2];
      ink[i*4+3]=bits[(i/3)|0];
      if(normal){normal[a]=norms[b];normal[a+1]=norms[b+1];normal[a+2]=norms[b+2]}
    }
    meshes.push({index:meshIndex,pos,ink,normal,nv,nt,count,center:times3(vecSum(lo,hi),.5),radius:times3(vecSum(hi,lo,-1),.5)});
  }
  for(let e of members){
    const mesh=e.mesh=meshes[e.index];
    e.center=vecSum(e.pos,point3(e.rows,mesh.center));
    e.radius=point3(e.rows.map(abs3),mesh.radius);
    triangleCount+=mesh.nt;
    if(mesh.nv!==(group.dynamic?group.vertices[e.id]:sourceParts[e.id][4]))throw Error('物体索引与网格不匹配。')
  }
  if(triangleCount!==group.triangles||k!==packet.byteLength)throw Error('解码不完整。');
  return {group,members,meshes}
}
function spaceOf(objects,amount){
 let lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];
 for(let e of objects){
   const center=vecSum(e.center,e.shift,amount-1);
   for(let i=0;i<3;i++){lo[i]=Math.min(lo[i],center[i]-e.radius[i]);hi[i]=Math.max(hi[i],center[i]+e.radius[i])}
 }
 return {center:times3(vecSum(lo,hi),.5),extent:times3(vecSum(hi,lo,-1),.5),radius:Math.max(1.e-6,Math.hypot(...vecSum(hi,lo,-1))*.5)}
}

function createPainter(canvas){
 const gl=canvas.getContext('webgl2',{alpha:false,antialias:false,depth:false,stencil:false,preserveDrawingBuffer:false,powerPreference:'high-performance'});
 if(!gl)throw Error('当前浏览器未启用 WebGL 2。可以在 Blender 工程的场景 02 里查看完整构件。');
 let width=0,height=0,target=null,base,attribute,depth,loaded=null;
 function program(vs,fs,uniforms){
   const p=gl.createProgram();
   for(let [stage,code] of [[gl.VERTEX_SHADER,vs],[gl.FRAGMENT_SHADER,fs]]){
     const sh=gl.createShader(stage);gl.shaderSource(sh,code);gl.compileShader(sh);
     if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS)){console.error(gl.getShaderInfoLog(sh));throw Error('此设备的着色器不能运行，请打开 Blender 工程查看。')}
     gl.attachShader(p,sh);gl.deleteShader(sh)
   }
   gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS)){console.error(gl.getProgramInfoLog(p));throw Error('无法启用三维着色。')}
   let u={p};for(const k of uniforms.split(' '))u[k]=gl.getUniformLocation(p,k);return u
 }
 const surface=program($('baseVS').textContent,$('baseFS').textContent,'clipMatrix normalMatrix sectionPlane shapeFactor sizeFactor lensDepth partId material shade highlightId');
 const filter=program($('endVS').textContent,$('endFS').textContent,'baseTex attrTex zTex depthScale logSpan shadeMode highlightId taps pitch aa');
 function release(remove=null){
   if(loaded){
     const gone=remove?new Set(remove):null;
     for(const mesh of loaded.meshes){
       if(gone&&!gone.has(mesh))continue;
       for(const vbo of (mesh.buffers||[]))gl.deleteBuffer(vbo);
       if(mesh.vao)gl.deleteVertexArray(mesh.vao)
     }
     loaded=gone?{meshes:loaded.meshes.filter(m=>!gone.has(m))}:null
   }
 }
 function freeTarget(){
   if(target){for(const t of [base,attribute,depth])gl.deleteTexture(t);gl.deleteFramebuffer(target)}
   width=height=0;target=null
 }
 function buffer(mesh,data,slot,width,type,normalized){
   const b=gl.createBuffer();mesh.buffers.push(b);gl.bindBuffer(gl.ARRAY_BUFFER,b);
   gl.bufferData(gl.ARRAY_BUFFER,data,gl.STATIC_DRAW);
   gl.enableVertexAttribArray(slot);gl.vertexAttribPointer(slot,width,type,normalized,0,0)
 }
 function load(q,more=false){
   if(!more||!loaded){release();loaded={meshes:[]}}
   loaded.meshes.push(...q.meshes);
   for(let m of q.meshes){
     m.buffers=[];m.vao=gl.createVertexArray();gl.bindVertexArray(m.vao);
     buffer(m,m.pos,0,3,gl.FLOAT,false);buffer(m,m.ink,1,4,gl.UNSIGNED_SHORT,true);
     if(m.normal)buffer(m,m.normal,2,3,gl.SHORT,true);
     m.pos=m.ink=m.normal=null
   }
   gl.bindVertexArray(null);
   if(gl.getError()!==gl.NO_ERROR)throw Error('可用图形内存不足，请关闭其他三维窗口后重试。')
 }
 function tex(slot,z){
   const texture=gl.createTexture();
   gl.bindTexture(gl.TEXTURE_2D,texture);
   gl.texStorage2D(gl.TEXTURE_2D,1,z?gl.DEPTH_COMPONENT24:gl.RGBA8,width,height);
   for(let [parameter,value] of [[gl.TEXTURE_MIN_FILTER,gl.NEAREST],[gl.TEXTURE_MAG_FILTER,gl.NEAREST],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,parameter,value);
   gl.framebufferTexture2D(gl.FRAMEBUFFER,slot,gl.TEXTURE_2D,texture,0);
   gl.bindTexture(gl.TEXTURE_2D,null);return texture
 }
 function resize(rough){
   let w=canvas.clientWidth,h=canvas.clientHeight;
   if(w*h<1)return 1;
   const cap=rough?(canvas.id==='liveMesh'?884736:1400000):3760000;
   let aa=Math.max(.25,Math.min(Math.max(devicePixelRatio,rough?1:1.72),Math.sqrt(cap/(w*h)),3000/w,2048/h));
   let tw=Math.max(1,Math.round(w*aa)),th=Math.max(1,Math.round(h*aa));
   if(tw===width&&th===height&&target)return aa;
   freeTarget();width=canvas.width=tw;height=canvas.height=th;
   target=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,target);
   base=tex(gl.COLOR_ATTACHMENT0,false);attribute=tex(gl.COLOR_ATTACHMENT1,false);depth=tex(gl.DEPTH_ATTACHMENT,true);
   gl.drawBuffers([gl.COLOR_ATTACHMENT0,gl.COLOR_ATTACHMENT1]);
   if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE)throw Error('视图缓冲未准备好，请缩小窗口重试。');
   return aa
 }

 function draw(view,rough=false){
   if(!loaded||gl.isContextLost())return;
   const aa=resize(rough);if(!width||!height)return;
   const basis=view.basis,rot=basis,lens=view.lens;
   const r=lens?null:spaceOf(view.shown,view.amount);
   const front=rot[2],extent=lens?1:dotProduct(abs3(front),r.extent)*1.14+Math.abs(dotProduct(front,vecSum(r.center,view.focus,-1)))+.0000005;
   const ySpan=view.span,xSpan=lens?ySpan*16/9:ySpan*width/height;
   const scale=[1/xSpan,1/ySpan,lens?(lens[1]+lens[0])/(lens[0]-lens[1]):-1/extent];
   const bias=lens?2*lens[0]*lens[1]/(lens[0]-lens[1]):0;
   const range=lens?Math.log2(lens[1]/lens[0]):0;
   const selected=view.current;
   gl.bindFramebuffer(gl.FRAMEBUFFER,target);gl.viewport(0,0,width,height);
   gl.disable(gl.DITHER);gl.disable(gl.BLEND);
   gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LESS);gl.depthMask(true);
   gl.clearColor(0,0,0,0);gl.clearDepth(1);
   gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
   const m=surface;gl.useProgram(m.p);
   if(lens){
     gl.uniform2f(m.lensDepth,1/lens[0],1/range);
     gl.uniform2f(m.shapeFactor,xSpan,ySpan);gl.uniform1f(m.sizeFactor,1)
   }else{
     gl.uniform2f(m.lensDepth,0,0);
     gl.uniform2f(m.shapeFactor,xSpan/r.radius,ySpan/r.radius);
     gl.uniform1f(m.sizeFactor,extent/r.radius)
   }
   gl.uniform1i(m.shade,view.shade);
   gl.uniform1i(m.highlightId,view.solo?0:selected);
   const matrix=new Float32Array(16),nm=new Float32Array(9);
   const ray=[rot[2],[0,0,1],[1,0,0],[0,-1,0]][view.cutDir];
   let at=0;
   if(view.slice>0){
      let a=Infinity,b=-Infinity;
      for(let e of view.shown){
        const z=dotProduct(e.center,ray),h=dotProduct(abs3(ray),e.radius);
        if(z-h<a)a=z-h;if(z+h>b)b=z+h
      }
      at=b-(b-a)*view.slice/100
   }
   matrix[15]=1.;
   for(let o of view.shown){
     const pos=lens?vecSum(o.pos,view.focus,-1):vecSum(vecSum(o.pos,view.focus,-1),o.shift,view.amount-1);
     const tr=point3(rot,pos);
     const [a,b,c]=o.cols;const d=1/dotProduct(a,cross3(b,c));
     const normal=[cross3(b,c),cross3(c,a),cross3(a,b)];
     for(let i=0;i<3;i++){
        for(let j=0;j<3;j++){
          matrix[4*j+i]=scale[i]*dotProduct(rot[i],o.cols[j]);
          nm[3*j+i]=dotProduct(rot[i],normal[j])*d
        }
        matrix[12+i]=scale[i]*tr[i]+(i===0?view.pan[0]:i===1?view.pan[1]:0)
     }
     if(lens){
       matrix[3]=-dotProduct(rot[2],a);matrix[7]=-dotProduct(rot[2],b);matrix[11]=-dotProduct(rot[2],c);
       matrix[14]+=bias;matrix[15]=-tr[2]
     }
     if(view.slice>0)gl.uniform4f(m.sectionPlane,dotProduct(ray,o.cols[0]),dotProduct(ray,o.cols[1]),dotProduct(ray,o.cols[2]),dotProduct(o.pos,ray)-at);
     else gl.uniform4f(m.sectionPlane,0,0,0,-1);
     gl.uniformMatrix4fv(m.clipMatrix,false,matrix);
     gl.uniformMatrix3fv(m.normalMatrix,false,nm);
     gl.uniform1i(m.material,o.kind);
     gl.uniform1i(m.partId,o.id);
     gl.bindVertexArray(o.mesh.vao);
     gl.drawArrays(gl.TRIANGLES,0,o.mesh.count)
   }
   gl.bindVertexArray(null);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
   gl.disable(gl.DEPTH_TEST);gl.viewport(0,0,width,height);
   const f=filter;gl.useProgram(f.p);let i=0;
   for(let [slot,texture] of [[f.baseTex,base],[f.attrTex,attribute],[f.zTex,depth]]){
     gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,texture);gl.uniform1i(slot,i++)
   }
   gl.uniform2f(f.pitch,1/width,1/height);gl.uniform1f(f.aa,aa);
   gl.uniform1f(f.depthScale,lens?.5*height/ySpan:extent*height/ySpan);gl.uniform1f(f.logSpan,range);
   gl.uniform1i(f.highlightId,view.solo?0:selected);
   gl.uniform1i(f.shadeMode,view.shade);
   gl.uniform1i(f.taps,rough?8:24);
   gl.drawArrays(gl.TRIANGLES,0,3);
   for(let i=0;i<3;i++){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,null)}
   gl.activeTexture(gl.TEXTURE0)
 }
 let depthReader=null;
 function distanceAt(x,y,lens){
   if(!target||!width||!height||!lens||gl.isContextLost())return 0;
   const b=canvas.getBoundingClientRect();
   const i=Math.floor((x-b.left)*width/b.width),j=height-1-Math.floor((y-b.top)*height/b.height);
   if(i<0||j<0||i>=width||j>=height)return 0;
   if(!depthReader){
     const f=program($('endVS').textContent,$('hitFS').textContent,'mapZ texelXY');
     f.target=gl.createFramebuffer();f.out=gl.createTexture();
     gl.activeTexture(gl.TEXTURE0);
     gl.bindTexture(gl.TEXTURE_2D,f.out);
     gl.texStorage2D(gl.TEXTURE_2D,1,gl.RGBA8,1,1);
     gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST);
     gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);
     gl.bindFramebuffer(gl.FRAMEBUFFER,f.target);
     gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,f.out,0);
     gl.bindTexture(gl.TEXTURE_2D,null);
     gl.bindFramebuffer(gl.FRAMEBUFFER,null);
     depthReader=f
   }
   const f=depthReader;
   gl.useProgram(f.p);gl.bindFramebuffer(gl.FRAMEBUFFER,f.target);gl.disable(gl.DEPTH_TEST);
   gl.viewport(0,0,1,1);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,depth);
   gl.uniform1i(f.mapZ,0);gl.uniform2i(f.texelXY,i,j);
   gl.drawArrays(gl.TRIANGLES,0,3);
   const bytes=new Uint8Array(4);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,bytes);
   gl.bindTexture(gl.TEXTURE_2D,null);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
   gl.viewport(0,0,width,height);
   const q=(bytes[0]+bytes[1]*256+bytes[2]*65536)/16777215;
   return q<.999999?lens[0]*Math.pow(lens[1]/lens[0],q):0
 }
 function read(x,y){
   if(!target||!width||!height)return 0;
   const box=canvas.getBoundingClientRect(),i=Math.floor((x-box.x)/box.width*width),j=height-1-Math.floor((y-box.y)/box.height*height);
   if(i<0||i>=width||j<0||j>=height)return 0;
   gl.bindFramebuffer(gl.READ_FRAMEBUFFER,target);gl.readBuffer(gl.COLOR_ATTACHMENT1);
   const rgba=new Uint8Array(4);gl.readPixels(i,j,1,1,gl.RGBA,gl.UNSIGNED_BYTE,rgba);
   gl.readBuffer(gl.COLOR_ATTACHMENT0);gl.bindFramebuffer(gl.READ_FRAMEBUFFER,null);
   return rgba[0]+256*rgba[1]
 }
 return {load,draw,read,distanceAt,release,clear(){release();freeTarget();canvas.width=canvas.height=20},get status(){return gl.getError()}}
}


function hallOf(group){
 if(group.zone!=='C')return group.zone;
 return group.id>=89&&group.id<=108?'C2':'C1'
}
// Orientation and cut depth of each building in the analysis view.
const hallViews={
 A:[[0.14,-0.794,0.594],0,0,[0,432,-58,689,411]],
 B:[[0.62,-0.71,0.331],3,48.5,[-2984,390,23,56,29]],
 C1:[[0.595,-0.741,0.3],0,41.2,[-4471,223,-7,64,39]],
 C2:[[0.946,-0.272,0.165],2,64.1,[-4474,-875,-1,78,30]],
 D:[[-0.41,-0.859,0.23],3,46.8,[-3148,1837,31,54,58]],
 E:[[0.89,-0.355,0.29],2,48.5,[-4413,1687,10,54,51]],
 F:[[-0.32,-0.937,0.139],0,0,[3120,312,4,171,112]],
 G:[[0.128,-0.923,0.36],3,28,[3051,1843,3,61,47]]
};
const routeViews={
 A:[[0.879,-0.343,0.306],2,49.56,[0,20,-28,391,237]],
 F:[[0.954,0.075,0.174],2,73.98,[3061.4,241,-12.9,6,5.5]],
 G:[[0.846,-0.452,0.286],2,48.9,[3051,1811,2,54,34]]
};
const nowFrame=()=>Math.min(9720,Math.max(1,Math.floor(movie.currentTime*60+.03)+1));
const viewer=(()=>{
 const modal=$('assembly'),stage=$('modStage'),canvas=$('meshCanvas'),filter=$('modSearch'),rows=$('modRows'),sel=$('modSelect'),zone=$('modZone'),expansion=$('explosion');
 const busy=$('modBusy'),styleButtons=els('[data-shade]'),tools=els('[data-model]');
 const actionButton=name=>modal.querySelector('[data-model="'+name+'"]');
 const mouse=new Map();let gesture=null;
 let engine,pack,active=0,solo=false,amount=1,modeIndex=0,seq=0,drawFrame=0,refineTimer=0,aimFrame=0;
 let latitude=.4,yaw=-1.1,focus=[0,0,0],pan=[0,0],span=1,homeSpan=1,orientation,firstShot=1,timerCopy=0;
 let lastRegion='',currentGroup=null,query='',result=[];
 let whole=false,slice=0,cutDir=0,preset=false;
 const cut=$('cutAmount'),cutAxis=$('cutDir');
 function setSlice(axis,value){
    slice=+value;cutDir=+axis;cut.value=String(slice);cutAxis.value=String(cutDir);
    $('cutValue').textContent=(+cut.value).toFixed(1).replace(/\.0$/,'')+'%'
 }
 function direction(){
   const sx=Math.sin(yaw),cx=Math.cos(yaw),sy=Math.sin(latitude),cy=Math.cos(latitude);
   return [[-sx,cx,0],[-cx*sy,-sx*sy,cy],[cx*cy,sx*cy,sy]]
 }
 const selectedPart=()=>pack?.members.find(n=>n.id===active);
 const visibleParts=()=>solo?[selectedPart()]:pack.members;
 function message(msg){
    busy.firstElementChild.textContent=msg;visible(busy,!!msg);
    for(const b of tools.concat(styleButtons))b.disabled=!!msg
 }
 function draw(cheap){
   if(!modal.open||!engine||!pack||canvas.clientWidth<2)return;
   try{
    engine.draw({shown:visibleParts(),current:active,solo,amount,focus,span,pan,basis:direction(),shade:modeIndex,slice:whole&&!solo?slice:0,cutDir},cheap);
    pathLayer.redraw(direction(),focus,span,pan)
   }catch(e){message(e.message)}
 }
 function redraw(cheap=false){
   clearTimeout(refineTimer);cancelAnimationFrame(drawFrame);
   drawFrame=requestAnimationFrame(()=>{drawFrame=0;draw(cheap)});
   if(cheap)refineTimer=setTimeout(()=>redraw(),165)
 }
 function fitView(only=false,crop=null){
   if(!pack)return;
   preset=!!crop;
   const scene=only?[selectedPart()]:visibleParts();
   let box=spaceOf(scene,amount);
   if(scene.length>1&&scene.some(p=>sourceParts[p.id][6]))box=spaceOf(scene,1);
   focus=box.center;pan=[0,0];
   const narrow=canvas.clientWidth<650;
   const vh=canvas.clientHeight;
   // Recenter above the lower bar rather than hiding small parts behind the controls.
   let low=(expansion.parentElement.hidden&&$('modSlice').hidden?76:128),top=53;
   if(vh<370){low=expansion.parentElement.hidden&&$('modSlice').hidden?44:82;top=38}
   if(pathLayer.active)low+=vh<370?32:43;
   let used=Math.max(.36,Math.min(.90,(vh-low-top)/vh));
   let aspect=canvas.clientWidth/Math.max(1,vh);
   const axes=direction();
   const ex=box.extent;
   let halfw=dotProduct(abs3(axes[0]),ex),halfh=dotProduct(abs3(axes[1]),ex);
   if(scene.length>1){
      halfw=halfh=0;
      for(const e of scene){
        let ref=vecSum(e.center,e.shift,(sourceParts[e.id][6]?1:amount)-1);
        const d=vecSum(ref,box.center,-1);
        halfw=Math.max(halfw,Math.abs(dotProduct(axes[0],d))+dotProduct(abs3(axes[0]),e.radius));
        halfh=Math.max(halfh,Math.abs(dotProduct(axes[1],d))+dotProduct(abs3(axes[1]),e.radius))
      }
   }
   if(crop){
      focus=crop.slice(0,3);
      halfw=crop[3];halfh=crop[4];
      if(pathLayer.active){
        let lowX=-halfw,highX=halfw,lowY=-halfh,highY=halfh;
        const path=modelCatalog.travel[pack.room][2];
        for(const point of path){
           const d=vecSum(point,focus,-1),x=dotProduct(axes[0],d),y=dotProduct(axes[1],d);
           lowX=Math.min(lowX,x-crop[3]*.095);highX=Math.max(highX,x+crop[3]*.095);
           lowY=Math.min(lowY,y-crop[4]*.098);highY=Math.max(highY,y+crop[4]*.098)
        }
        focus=vecSum(vecSum(focus,axes[0],.5*(highX+lowX)),axes[1],.5*(highY+lowY));
        halfw=.5*(highX-lowX);halfh=.5*(highY-lowY);
      }
   }
   const width=halfw/(aspect*(narrow?.885:.904));
   const height=halfh/used;
   span=Math.max(1e-6,width,height,crop?0:.30*box.radius)*(crop?1:1.046);
   homeSpan=span;
   pan[1]=Math.max(0,Math.min(.33,(low-top)/Math.max(1,vh)));
   redraw()
 }
 function setAngle(vector){
   yaw=Math.atan2(vector[1],vector[0]);
   latitude=Math.asin(Math.min(.9999999,Math.max(-.9999999,vector[2])))
 }
 function center(){
   if(!pack)return;
   if(whole&&!solo){
      const [look,axis,value,crop]=hallViews[hallOf(currentGroup)];
      setAngle(look);setSlice(axis,value);
      fitView(false,crop);
      homeSpan=span;
      redraw()
   }else {setAngle(orientation);fitView()}
 }
 function zoomBy(amount0,x,y){
   if(!pack)return;
   const b=canvas.getBoundingClientRect();
   const xx=x==null?0:2*(x-b.left)/b.width-1,yy=y==null?0:1-2*(y-b.top)/b.height;
   const next=Math.min(homeSpan*40,Math.max(homeSpan/95,span/amount0)),k=span/next;
   pan=[xx+(pan[0]-xx)*k,yy+(pan[1]-yy)*k];
   preset=false;span=next;redraw(true)
 }
 function chooseZone(value){
   zone.value=value;sel.replaceChildren();
   for(let a of bundles)if(a.zone===value)sel.append(new Option(a.title,a.id));
   lastRegion=value
 }
 function nice(id,sub=false){
   const a=sourceParts[id],name=a[0].replace(/^[A-H]\s*｜\s*/,'').replace(/^拆 \d+\s*\/\s*/,'');
   if(a[1])return sub?a[0]:a[1].replace(/^样 \w+\s*•\s*/,'');
   return sub?(a[6]||a[7]):name
 }
 const terms=sourceParts.map(a=>a?[...a.slice(0,4),...a.slice(6)].join(' ').toLowerCase().replace(/\s+/g,''):'');
 function mark(bring=true){
   for(const b of rows.children){
      const hit=Number(b.dataset.id)===active;b.classList.toggle('chosen',hit);
      if(hit){
        b.setAttribute('aria-current','true');
        if(bring){const f=b.getBoundingClientRect(),r=rows.getBoundingClientRect();
         if(f.top<r.top||f.bottom>r.bottom)rows.scrollTop+=f.top-r.top-(r.height-f.height)/2}
      }else b.removeAttribute('aria-current')
   }
 }
 function populate(clear=false){
   if(clear)filter.value='';
   query=filter.value.trim().toLowerCase();
   const words=query.split(/\s+/);
   result=query?sourceParts.map((a,i)=>i).filter(i=>i>0&&words.every(w=>terms[i].includes(w))):currentGroup.parts;
   const n=result.length;
   $('modCollection').textContent=query?'匹配的构件':'组内构件';
   $('modMatches').textContent=numberText(n);
   const frag=document.createDocumentFragment();
   if(!n){
     const p=document.createElement('p');p.textContent='没有找到匹配的构件';frag.appendChild(p);
     const reset=document.createElement('button');reset.textContent='返回当前构件组';reset.onclick=()=>populate(true);frag.appendChild(reset)
   }else for(const id of result){
     const button=document.createElement('button');button.dataset.id=id;
     button.title=sourceParts[id][0];button.textContent=nice(id);
     if(query||sourceParts[id][1]){
       const sub=document.createElement('span');sub.textContent=nice(id,true);
       button.append(sub)
     }
     button.onclick=()=>{if(pack&&(currentGroup.id===entries[id].id||(whole&&pack.room===hallOf(entries[id]))))choose(id);else navigate(id,0,false);drawer(false)};
     frag.appendChild(button)
   }
   rows.replaceChildren(frag);rows.scrollTop=0;mark()
 }
 function drawer(on){
   modal.classList.toggle('choosing',on);
   $('modDrawer').setAttribute('aria-expanded',String(on));
   if(on)mark()
 }
 function label(){
   const o=sourceParts[active],g=currentGroup;
   const multi=whole||g.parts.length>1,explode=!!o[6];
   $('assemblyGroup').textContent=g.name;
   $('modItem').textContent=o[1]?o[0]+'  /  '+nice(active):o[0];
   $('modItem').title=$('modItem').textContent;
   $('modDetail').textContent=numberText(o[4])+' 顶点　'+numberText(o[5])+' 面';
   $('modCount').textContent=solo||!multi?'单个构件':numberText(pack.members.length)+' 个构件　'+numberText(pack.members.reduce((n,r)=>n+sourceParts[r.id][5],0))+' 面';
   const wide=actionButton('whole');
   visible(wide,g.zone!=='H');wide.setAttribute('aria-pressed',String(whole));
   wide.querySelector('span').textContent=whole?'组内':'整区';wide.title=whole?'查看当前构件组　A':'查看整个展区　A';
   visible($('modSlice'),whole&&!solo);
   pathLayer.choose(whole&&!solo?hallOf(g):null,mode==='film'?nowFrame():Math.round((views[firstShot-1]?.ref?.sec||0)*60)+1);
   const key=actionButton('solo');
   key.setAttribute('aria-pressed',String(solo));key.querySelector('span').textContent=solo?(whole?'返回':'整组'):'单件';
   key.disabled=!multi;key.title=solo?'查看所属构件组　/':'仅查看选中构件　/';
   key.setAttribute('aria-label',key.title.split('　')[0]);
   actionButton('frame').disabled=false;
   $('modStudy').disabled=false;
   aimFrame=partCatalog.others[active][0]||g.shots[0]||firstShot;
   $('modStudy').querySelector('span').textContent=(partCatalog.others[active].length?'机位 ':'展区 ')+pad(aimFrame);
   $('modStudy').title=(partCatalog.others[active].length?'跳转到该构件附近的详览机位':'此构件在详览中被遮挡，返回同组或同展区机位')+' '+pad(aimFrame);
   $('modCopy').title='复制物体名　'+o[0];$('modCopy').querySelector('span').textContent='复制物体名';
   visible($('modExplode'),explode&&!solo);
   if(explode){$('rigLabel').textContent='展开度';$('rigLabel').title=o[6];expansion.value=Math.round(amount*100);$('rigValue').textContent=expansion.value+'%'}
   mark()
 }
 function choose(id){
   if(!pack||!pack.members.some(p=>p.id===id))return;
   active=id;
   if(currentGroup!==entries[id]){
      currentGroup=entries[id];sel.value=String(currentGroup.id);
      populate(!query)
   }
   label();if(solo)fitView();else redraw()
 }
 function isolate(){
   if(!pack||pack.members.length<2)return;
   solo=!solo;label();if(whole&&!solo)center();else fitView()
 }
 async function navigate(id,shot=0,clear=true,all=false){
   if(!modal.open||!entries[id])return;
   const g=entries[id];const stamp=++seq;
   const full=all&&g.zone!=='H',room=hallOf(g);
   const already=pack&&(full&&whole?pack.room===room:!full&&!whole&&pack.group.id===g.id);
   if(!whole||!full||hallOf(currentGroup)!==room)pathLayer.choose(null,0);
   whole=full;
   currentGroup=g;active=id;mouse.clear();gesture=null;
   firstShot=shot||partCatalog.others[id][0]||g.shots[0]||1;
   if(lastRegion!==g.zone)chooseZone(g.zone);
   sel.value=String(g.id);
   $('assemblyGroup').textContent=g.name;
   $('modItem').textContent=sourceParts[id][0];$('modDetail').textContent='';
   $('modStudy').disabled=true;
   populate(clear);
   message('读取构件…');
   visible($('modExplode'),false);visible($('modSlice'),false);
   try{
      if(!engine)engine=createPainter(canvas);
      if(!already){
        pack=null;engine.release();
        let allRecords={group:g,members:[],room};
        const src=full?bundles.filter(b=>hallOf(b)===room):[g];
        for(let j=0;j<src.length;j++){
          const h=src[j];
          if(src.length>1)message('读取构件　'+(j+1)+' / '+src.length);
          const bytes=await readAssembly(h.id);
          if(stamp!==seq||!modal.open)return;
          const record=await decodeParts(h,bytes);
          if(stamp!==seq||!modal.open)return;
          engine.load(record,j>0);
          for(const member of record.members)allRecords.members.push(member)
        }
        pack=allRecords
      }
      amount=1;solo=false;
      const object=selectedPart();
      let assembly=spaceOf(pack.members,amount),own=spaceOf([object],amount);
      if(!whole && g.zone!=='H' && g.parts.length>1 && (own.radius<.16*assembly.radius||!partCatalog.others[id].length))solo=true;
      orientation=shot||partCatalog.others[id][0]?modelCatalog.poses[firstShot]:[.472,-.772,.426];
      if(g.zone==='H' && !shot)orientation=[.51,-.774,.376];
      if(!shot && solo)orientation=[.519,-.763,.384];
      message('');label();center()
   }catch(err){
      if(stamp!==seq)return;
      pack=null;message(err.message||'请确认图录和 assets 文件夹位于同一目录。')
   }
 }
 function open(id=0,frame=selected.i,overview=false){
   if(!id)return;
   if(!modal.open){clear();modal.showModal()}
   drawer(false);
   if(matchMedia('(pointer:coarse)').matches)$('modHint').textContent='单指旋转　双指缩放和平移';
   navigate(id,frame,true,overview)
 }
 function clear(){
   if(modal.open)return;
   ++seq;cancelAnimationFrame(drawFrame);clearTimeout(refineTimer);clearTimeout(timerCopy);
   pathLayer.choose(null,0);engine?.clear();pack=null;mouse.clear();gesture=null;drawer(false);
   rows.replaceChildren();filter.value='';canvas.classList.remove('spin','shift')
 }
 function goStudy(){
   const f=aimFrame;modal.close();
   if(locator.on)locator.begin(false);
   if(search.value)queryChanged(true);
   showView(views[f-1],true);goTop()
 }

 function rotate(x,y){
   preset=false;yaw+=x;latitude=Math.min(Math.PI*.49999,Math.max(-Math.PI*.49999,latitude+y));redraw(true)
 }
 function panBy(x,y){
   preset=false;pan[0]+=2*x/Math.max(1,canvas.clientWidth);pan[1]-=2*y/Math.max(1,canvas.clientHeight);redraw(true)
 }
 function pinch(){
   const pts=[...mouse.values()];
   const p=pts[0],q=pts[1];
   return [(p.x+q.x)/2,(p.y+q.y)/2,Math.max(3,Math.hypot(q.x-p.x,q.y-p.y))]
 }
 function finish(e,cancel){
   const v=mouse.get(e.pointerId);
   if(!v)return;
   mouse.delete(e.pointerId);
   if(!cancel&&pack&&!v.moved&&!v.move&&!gesture&&e.button===0){
     let id=engine.read(e.clientX,e.clientY);
     if(id)choose(id)
   }
   if(mouse.size<2)gesture=null;
   if(!mouse.size){canvas.classList.remove('spin','shift');redraw()}
 }
 function bind(){
   for(const g of db.groups)zone.append(new Option(g[0]+'  '+g[1],g[0]));
   zone.onchange=()=>{chooseZone(zone.value);navigate(bundles[+sel.value-1].parts[0],0,true,zone.value!=='H')};
   sel.onchange=()=>navigate(bundles[+sel.value-1].parts[0]);
   filter.oninput=()=>populate(false);
   filter.onkeydown=e=>{
    if(e.key==='Enter'&&result.length){e.preventDefault();filter.blur();drawer(false);navigate(result[0],0,false)}
    if(e.key==='Escape'&&filter.value){e.preventDefault();e.stopPropagation();populate(true)}
   };
   modal.addEventListener('close',clear);
   modal.addEventListener('cancel',e=>{if(modal.classList.contains('choosing')){e.preventDefault();drawer(false)}});
   $('modDrawer').onclick=()=>drawer(!modal.classList.contains('choosing'));
   $('modQuit').onclick=()=>modal.close();
   $('modStudy').onclick=goStudy;
   $('modCopy').onclick=async()=>{
     const id=active;
     const text=sourceParts[id][0];
     let ok=false;
     try{await navigator.clipboard.writeText(text);ok=true}catch{}
     if(!ok){
       const t=document.createElement('textarea');t.value=text;t.readOnly=true;t.style.position='fixed';t.style.opacity='0';modal.appendChild(t);t.select();
       try{ok=document.execCommand('copy')}catch{}t.remove()
     }
     if(!modal.open||active!==id)return;
     if(!ok){const el=$('modItem'),range=document.createRange();range.selectNodeContents(el);getSelection().removeAllRanges();getSelection().addRange(range)}
     const el=$('modCopy').querySelector('span');el.textContent=ok?'已复制':'请手动复制';
     clearTimeout(timerCopy);timerCopy=setTimeout(()=>el.textContent='复制物体名',1950)
   };
   for(let btn of styleButtons)btn.onclick=()=>{
     modeIndex=Number(btn.dataset.shade);
     styleButtons.forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));
     redraw()
   };
   actionButton('reset').onclick=e=>{if(e.shiftKey&&whole&&!solo){setSlice(cutDir,0);fitView()}else center()};
   actionButton('frame').onclick=()=>fitView(true);
   actionButton('in').onclick=()=>zoomBy(1.28);
   actionButton('out').onclick=()=>zoomBy(1/1.28);
   actionButton('solo').onclick=isolate;
   expansion.oninput=()=>{amount=Number(expansion.value)/100;$('rigValue').textContent=expansion.value+'%';redraw(true)};
   canvas.oncontextmenu=e=>e.preventDefault();
   canvas.addEventListener('pointerdown',e=>{
     if(modal.classList.contains('choosing')){drawer(false);return}
     if(!pack)return;
     if(e.button!==0&&e.button!==1&&e.button!==2)return;
     e.preventDefault();canvas.focus({preventScroll:true});canvas.setPointerCapture(e.pointerId);
     let move=e.shiftKey||e.button!==0;
     mouse.set(e.pointerId,{x:e.clientX,y:e.clientY,x0:e.clientX,y0:e.clientY,move,moved:false});
     canvas.classList.add(move?'shift':'spin');
     if(mouse.size>1){gesture=pinch();for(const p of mouse.values())p.moved=true}
   });
   canvas.addEventListener('pointermove',e=>{
     let p=mouse.get(e.pointerId);if(!p||!pack)return;
     const x=e.clientX,y=e.clientY,dx=x-p.x,dy=y-p.y;
     if(!p.moved&&Math.hypot(x-p.x0,y-p.y0)>4)p.moved=true;
     if(!p.moved)return;
     p.x=x;p.y=y;
     if(gesture&&mouse.size>1){
       const current=pinch();
       panBy(current[0]-gesture[0],current[1]-gesture[1]);zoomBy(current[2]/gesture[2],current[0],current[1]);gesture=current;
     }else if(p.move)panBy(dx,dy);
     else rotate(-dx*5.6/Math.max(450,canvas.clientWidth),dy*4.6/Math.max(440,canvas.clientHeight))
   });
   canvas.addEventListener('pointerup',e=>finish(e,false));
   canvas.addEventListener('pointercancel',e=>finish(e,true));
   canvas.addEventListener('lostpointercapture',e=>finish(e,true));
   canvas.addEventListener('wheel',e=>{
     if(e.metaKey)return;e.preventDefault();
     let dy=e.deltaY*(e.deltaMode?19:1);
     zoomBy(Math.exp(-Math.min(130,Math.max(-130,dy))*.0019),e.clientX,e.clientY)
   },{passive:false});
   canvas.addEventListener('dblclick',e=>{if(!pack)return;e.preventDefault();fitView(true)});
   canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();++seq;pack=null;engine=null;message('图形上下文已中断，正在等待恢复…')});
   canvas.addEventListener('webglcontextrestored',()=>{if(modal.open&&currentGroup)navigate(active,firstShot,true,whole)});
   window.addEventListener('resize',()=>{if(modal.open&&pack)fitView(false,preset&&whole&&!solo?hallViews[hallOf(currentGroup)][3]:null)});
   modal.addEventListener('keydown',e=>{
     if(e.ctrlKey||e.altKey||e.metaKey||e.target.matches('input,select')||!pack)return;
     const k=e.key.toLowerCase();
     if(k==='0')center();
     else if(k==='home'&&whole&&!solo){setSlice(cutDir,0);fitView()}
     else if(k==='+'||k==='=')zoomBy(1.2);
     else if(k==='-')zoomBy(1/1.2);
     else if(k==='f')fitView(true);
     else if(k==='/')isolate();
     else if(k==='a'&&currentGroup.zone!=='H')navigate(active,firstShot,true,!whole);
     else if(k==='arrowleft'||k==='arrowright')rotate(k==='arrowleft'?.12:-.12,0);
     else if(k==='arrowup'||k==='arrowdown')rotate(0,k==='arrowup'?.1:-.1);
     else return;
     e.preventDefault()
   });
   $('toModel').onclick=()=>open(locator.key,selected.i);
   $('modelTab').onclick=overview;
   pathLayer.attach(()=>{
     if(whole&&!solo&&preset)fitView(false,hallViews[hallOf(currentGroup)][3]);else redraw()
   },bounds=>{
     const route=routeViews[pack.room];
     if(route){
       const [view,axis,amount,area]=route;
       setAngle(view);setSlice(axis,amount);fitView(false,area);preset=false;
       return
     }
     preset=false;
     focus=bounds.center;pan=[0,Math.min(.33,115/canvas.clientHeight)];
     const basis=direction(),vw=canvas.clientWidth,vh=canvas.clientHeight;
     const use=Math.max(.32,1-(vh<370?156:224)/vh);
     const radius=bounds.radius;
     span=homeSpan=Math.max(dotProduct(abs3(basis[0]),radius)*1.27*vh/vw,dotProduct(abs3(basis[1]),radius)*1.1/use,.34*Math.hypot(...radius),.05);
     redraw()
   },frame=>{
     modal.close();resumeView=null;openFilm((frame-1)/60,true)
   });
   actionButton('whole').onclick=()=>navigate(active,firstShot,true,!whole);
   cut.oninput=()=>{setSlice(cutAxis.value,cut.value);redraw(true)};
   cutAxis.onchange=()=>{setSlice(cutAxis.value,+cut.value||35);redraw()};
 }
 function overview(){
   if(mode==='film')movie.pause();
   const item=mode==='film'?(chapters.slice().reverse().find(r=>r.frame<=nowFrame())?.v?.i||1):selected.i;
   const id=mode==='model'&&locator.fixed?locator.key:modelCatalog.primary[item-1];
   open(id,item,true)
 }
 bind();
 return {open,overview,get whole(){return whole},get cut(){return slice},close(){modal.close()},get active(){return active},get ready(){return !!pack&&busy.hidden&&!drawFrame},get solo(){return solo},get count(){return pack?.members.length||0},get status(){return engine?.status},get angle(){return [latitude,yaw,span]},get group(){return currentGroup?.id},get amount(){return amount}}
})();

