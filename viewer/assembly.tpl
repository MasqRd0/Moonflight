<dialog id="assembly" aria-labelledby="assemblyTitle">
 <div class="modHeader">
   <div class="modHeading"><svg><use href="#cube"/></svg><span id="assemblyTitle">三维模型</span><i></i><span id="assemblyGroup"></span></div>
   <div class="row">
     <button id="modDrawer" aria-label="构件列表" title="构件列表" aria-expanded="false"><svg><use href="#modList"/></svg>构件</button>
     <button class="ic" id="modQuit" title="关闭　Esc" aria-label="关闭三维视图"><svg><use href="#close"/></svg></button>
   </div>
 </div>
 <div class="modBody">
   <div class="modStage" id="modStage">
    <canvas id="meshCanvas" width="20" height="20" tabindex="0" aria-label="构件模型。拖动旋转，右键平移，滚轮缩放。可用方向键旋转、加减键缩放，按零复位。"></canvas>
    <canvas id="pathInk" width="1" height="1" aria-hidden="true" hidden></canvas>
    <div class="modOverlay">
     <div class="modHint"><span id="modCount"></span><span id="modHint">拖动旋转　右键平移　滚轮缩放</span></div>
     <div class="modStyle" role="group" aria-label="着色与轨迹">
      <button id="pathMode" title="在模型中查看飞行摄影机的轨迹" aria-pressed="false" hidden><svg><use href="#routeCurve"/></svg>运镜</button>
      <button data-shade="0" aria-pressed="true" title="显示模型颜色">原色</button><button data-shade="1" aria-pressed="false" title="浅色材质">白模</button><button data-shade="2" aria-pressed="false" title="显示网格的实际边线">布线</button>
     </div>
    </div>
    <div class="modControls">
     <div id="modExplode" hidden><label for="explosion" id="rigLabel">展开度</label><input type="range" id="explosion" min="0" max="100" step="1" value="100"><output for="explosion" id="rigValue">100%</output></div>
     <div id="pathControls" hidden>
      <button id="followPath" aria-label="播放轨迹" title="播放轨迹"><svg><use href="#play"/></svg></button>
      <output id="pathTime" for="pathFrame"></output>
      <input id="pathFrame" type="range" min="1" max="9720" step="1" value="1" aria-label="飞行帧号">
      <button id="framePath" title="将画面对准这段轨迹" aria-label="聚焦这段轨迹"><svg><use href="#findPart"/></svg></button>
      <button id="toFilm" title="从该帧播放成片" aria-label="从该帧播放成片"><svg><use href="#cinema"/></svg></button>
     </div>
     <div id="modSlice" hidden><select id="cutDir" title="剖切方向" aria-label="剖切方向"><option value="0">正面剖切</option><option value="1">自上向下</option><option value="2">自东向西</option><option value="3">自南向北</option></select><input type="range" id="cutAmount" aria-label="移除前方遮挡物的比例" min="0" max="99.5" step=".1" value="0"><output for="cutAmount" id="cutValue">0%</output></div>
     <div class="modTools">
      <button data-model="reset" title="恢复初始方向　0　　显示全部　Shift ＋ 单击或 Home"><svg><use href="#modReset"/></svg>复位</button>
      <button data-model="frame" title="将选中物体放大至视图中央　F"><svg><use href="#findPart"/></svg>聚焦</button>
      <i></i>
      <button data-model="whole" title="完整展区　A" aria-pressed="false"><svg><use href="#blocks"/></svg><span>整区</span></button>
      <button data-model="solo" title="仅查看选中物体　/ " aria-pressed="false"><svg><use href="#cube"/></svg><span>单件</span></button>
      <i></i>
      <button data-model="out" title="缩小" aria-label="缩小"><svg><use href="#minus"/></svg></button>
      <button data-model="in" title="放大" aria-label="放大"><svg><use href="#plus"/></svg></button>
     </div>
    </div>
    <div id="modBusy" role="status"><span>读取构件</span></div>
   </div>
   <div class="modSide" id="modSide">
     <div class="modFilters">
      <select id="modZone" aria-label="选择展区"></select>
      <select id="modSelect" aria-label="选择构件组"></select>
      <label class="modFind"><svg><use href="#magnify"/></svg><input type="search" id="modSearch" placeholder="搜索所有构件" spellcheck="false" autocomplete="off" aria-label="搜索所有构件"></label>
     </div>
     <div class="modLabel"><span id="modCollection">组内物体</span><span class="mono" id="modMatches"></span></div>
     <div id="modRows" role="navigation" aria-label="构件名录"></div>
   </div>
 </div>
 <div class="modFooter">
  <div class="modSelected"><span id="modItem"></span><span id="modDetail"></span></div>
  <div class="modLinks">
    <button id="modCopy" title="复制到 Blender 大纲视图后查找此物体"><svg><use href="#copyThing"/></svg><span>复制物体名</span></button>
    <button id="modStudy"><svg><use href="#fit"/></svg><span></span></button>
  </div>
 </div>
</dialog>
