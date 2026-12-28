
const cmp=$('compare'),split=$('split'),panel=$('wipe');
const shots=db.pairs.map(([i,n,f,title])=>({i,n,t:(n-1)/60,f,title}));
let pick=0,pairVersion=0;
function divide(){
 const v=+split.value/10;
 panel.style.setProperty('--cut',v+'%');
 split.setAttribute('aria-valuetext','模型百分之'+v+'，成片百分之'+(100-v).toFixed(1));
 const lim=panel.getBoundingClientRect().width;
 visible($('tagModel'),v*lim/100>80);
 visible($('tagFilm'),(100-v)*lim/100>80)
}
function selectSample(k){
 pick=(k+shots.length)%shots.length;
 const s=shots[pick],p='assets/pairs/'+pad(s.i,2)+'_',version=++pairVersion;
 $('pairTitle').textContent=s.title;
 $('pairNumber').textContent=pad(pick+1,2)+' / '+shots.length;
 $('pairFrame').textContent='场景 01　F '+pad(s.n,4);
 $('pairShot').innerHTML=icon('play')+'成片 <span class="mono">'+time(s.t)+'</span>';
 $('pairStudy').innerHTML=icon('cube')+'详览 <span class="mono">'+pad(s.f)+'</span>';
 $('pairShot').title='从成片第 '+s.t.toFixed(3)+' 秒播放';
 $('pairStudy').title='场景 02　'+views[s.f-1].name;
 $('photoF').alt=s.title+' · 成片';
 $('photoM').alt=s.title+' · 模型';
 panel.classList.add('busy');visible($('pairMessage'),true);$('pairMessage').textContent='正在读取图片';
 const items=[$('photoF'),$('photoM')];
 const done=items.map((a,i)=>{a.src=p+(i?'model':'film')+'.webp';return a.decode()});
 Promise.all(done).then(()=>{if(version!==pairVersion)return;panel.classList.remove('busy');visible($('pairMessage'),false);divide()}).catch(()=>{if(version===pairVersion)$('pairMessage').textContent='图片读取失败，请检查 assets/pairs 目录'});
}
function matchHere(){
 const t=mode==='film'?movie.currentTime:selected.ref.sec;
 movie.pause();cmp.showModal();
 split.value=500;divide();
 let nearest=0;
 for(let i=1;i<shots.length;i++)if(Math.abs(shots[i].t-t)<Math.abs(shots[nearest].t-t))nearest=i;
 selectSample(nearest)
}
$('match').onclick=matchHere;
split.oninput=divide;
$('pairClose').onclick=()=>cmp.close();
$('pairBack').onclick=()=>selectSample(pick-1);
$('pairNext').onclick=()=>selectSample(pick+1);
$('pairShot').onclick=()=>{
 const s=shots[pick];cmp.close();resumeView=null;openFilm(s.t,true)
};
$('pairStudy').onclick=()=>{
 const s=shots[pick];cmp.close();queryChanged(true);showView(views[s.f-1],true);goTop()
};
cmp.addEventListener('click',e=>{
 const b=cmp.getBoundingClientRect();
 if(e.clientX<b.left||e.clientY<b.top||e.clientX>b.right||e.clientY>b.bottom)cmp.close()
});
cmp.addEventListener('keydown',e=>{
 if(e.ctrlKey||e.altKey||e.metaKey)return;
 const k=e.key.toLowerCase();
 if(k==='pageup'||k==='pagedown'||(e.target!==split&&(k==='arrowleft'||k==='arrowright'))){
    e.preventDefault();selectSample(pick+((k==='pageup'||k==='arrowleft')?-1:1))
 }else if(k==='0'){split.value=500;divide()}
 else if(e.target===split&&(k==='arrowleft'||k==='arrowright')){
    e.preventDefault();split.value=+split.value+(k==='arrowleft'?-25:25);divide()
 }
});
window.addEventListener('resize',()=>{if(cmp.open)divide()});

