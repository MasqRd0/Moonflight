
<dialog id="compare" aria-label="同机位对照">
<div class="row pairHeader">
 <div class="pairGroup pairTitle"><span class="mono" id="pairNumber"></span><span id="pairTitle"></span></div>
 <span class="frameTag" id="pairFrame"></span>
 <button class="ic" id="pairClose" aria-label="关闭同机位对照" title="关闭  Esc" autofocus><svg><use href="#close"/></svg></button>
</div>
<figure class="pairCanvas busy" id="wipe">
 <img id="photoF" alt="4K 影片的静帧">
 <img id="photoM" alt="同一摄影机下的立体模型">
 <span class="pairTag" id="tagModel">模型</span><span class="pairTag right" id="tagFilm">成片</span>
 <span class="splitbar"><em><svg viewBox="0 0 24 24"><path d="m8 7-5 5 5 5m8-10 5 5-5 5"/></svg></em></span>
 <input aria-label="拖动查看模型和成片，数值为左侧模型所占百分比" type="range" id="split" value="50" min="0" max="1000" step="1">
 <span id="pairMessage" role="status">正在读取图片</span>
</figure>
<div class="row pairFooter">
 <div class="pairGroup pairLinks"><button id="pairShot"></button><i></i><button id="pairStudy"></button></div>
 <span id="pairHint">左右拖动画面，对照同一机位下的模型与成片</span>
 <div class="pairGroup">
  <button class="ic" id="pairBack" aria-label="上一帧对照" title="上一组  ←"><svg><use href="#left"/></svg></button>
  <button class="ic" id="pairNext" aria-label="下一帧对照" title="下一组  →"><svg><use href="#right"/></svg></button>
 </div>
</div>
</dialog>
