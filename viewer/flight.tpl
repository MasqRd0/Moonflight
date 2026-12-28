<dialog id="onBoard" aria-label="摄影机视图">
 <header class="skyTop">
  <div class="skyTopName"><svg><use href="#viewfinder"/></svg><span>摄影机视图</span><i></i><span id="skyZone"></span></div>
  <div class="skyStyles" role="group" aria-label="视图着色">
   <button data-channel="0" aria-pressed="true">原色</button><button data-channel="1" aria-pressed="false">白模</button><button data-channel="2" aria-pressed="false">布线</button>
  </div>
  <button id="skyQuit" class="ic" aria-label="退出摄影机视图" title="关闭　Esc"><svg><use href="#close"/></svg></button>
 </header>
 <div class="skyFrame" id="skyFrame">
   <canvas id="liveMesh" width="10" height="10" tabindex="0" aria-label="场景 01 的摄影机。点选构件，拖动环视，滚轮缩放。按 0 回到运镜，空格播放，左右键逐帧切换。"></canvas>
   <button hidden id="skyRestore" title="回到这一帧的原机位　0"><svg><use href="#modReset"/></svg>回到原机位</button>
   <div id="skyBusy" role="status"><span>正在载入模型</span></div>
 </div>
 <footer class="skyBottom">
   <div class="skyProgress">
    <button class="ic" id="skyPlay" aria-label="播放运镜" title="播放运镜　空格"><svg><use href="#play"/></svg></button>
    <span id="skyClock" class="mono">00:00.000</span>
    <input type="range" id="skySlider" min="1" max="9720" value="1" step="1" aria-label="飞行镜头帧号">
    <button class="ic" id="skyPrev" title="前一帧　←" aria-label="前一帧"><svg><use href="#left"/></svg></button>
    <label class="mono" for="skyNumber">F</label>
    <input class="mono" id="skyNumber" title="输入 Blender 帧号" type="number" inputmode="numeric" min="1" max="9720" value="1" aria-label="输入帧号">
    <button class="ic" id="skyNext" title="下一帧　→" aria-label="下一帧"><svg><use href="#right"/></svg></button>
   </div>
   <div class="skyInfo">
     <div id="skyName" title="单击可见网格，可以查找对应的 Blender 物体"></div>
     <div class="skyActions">
       <button id="skyCopy" hidden title="复制 Blender 场景 01 中的名称"><svg><use href="#copyThing"/></svg><span>复制原名</span></button>
       <button id="skyDetail" hidden title="从其他角度查看选中的构件"><svg><use href="#cube"/></svg><span>三维查看</span></button>
       <button id="skyBack" title="在影片中查看此帧"><svg><use href="#cinema"/></svg><span>查看成片</span></button>
     </div>
   </div>
 </footer>
</dialog>
