"""Assemble the offline WebGL gallery using only the Python standard library."""
from pathlib import Path
import argparse, csv, io, json
from paired_data import pairs

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"

# The ranges are observation stations in Blender scene 02. Time offsets below are SOURCE seconds.
LABELS=[
 ('A','环港与光井','环港',24),
 ('B','货运甬道','货廊',72),
 ('C','高架与炉廊','炉廊',88.46),
 ('D','月桥与升降井','月桥',118.8),
 ('E','折返与中枢','中枢',145.4),
 ('F','外庭与瀑布','外庭',156.45),
 ('G','断阶与终门','终门',160.53),
 ('H','机件分解','机件',75.64)]
INDEX=[
 (1,24,'环港全景','从南面沿主轴看向星港，依次可见门楼、环炉和中央天井。'),
 (2,2.6,'起飞台','从外缘看起飞台的悬臂、台底的圆盘和窄灯槽。'),
 (6,7.65,'外缘回廊','沿弧形外廊绕行，暖窗、灯舱和门楼分列在飞行线两侧。'),
 (13,13.4,'门楼','门楼两端向外伸出飞撑，巡灯沿门楣上方排开。'),
 (19,19.62,'角楼','角楼的弧板顺着塔身收拢，塔顶以层叠百叶收口。'),
 (23,24.2,'观测塔','塔身托起两道交叉金属环，转轴下方是分格的灯室。'),
 (28,30.65,'内侧斜街','弯塔背后的斜街接入环廊，偏转环与灯座嵌在高台上。'),
 (34,36.33,'琥珀井','环炉围绕下沉平台展开，弧廊和检修桥横跨内外两道圆环。'),
 (42,39.45,'外港塔群','从外围塔群往回看，长挑檐搭在收窄的扶壁和拱肩上。'),
 (48,42.75,'星门横廊','横廊将两侧门楼连接起来，折檐下留有弧形托座。'),
 (54,45.55,'中庭','中央银盘向两翼展开，十一层弧阶沿着圆盘的曲率排列。'),
 (61,49.1,'光井上层','光井逐层下沉，井口的回廊和明窗向下过渡至第一道石拱。'),
 (66,55.07,'光井下层','两侧壁体之间横跨反拱、低桥与斜撑，沿井道的高度依次错开。'),
 (73,59.7,'下层桥身','桥心束带扣住横梁两侧，斜拱在下方承托桥身。'),
 (75,64.7,'泊船厅','门前的弧形石台一直延伸到外廊，边缘有轮纹、压条和切角。'),
 (79,67.97,'装运口','货匣由上方的起重装置悬吊，箱盖带有金属锁边。'),
 (83,71.58,'货道','侧壁出货口交替排列，箱体沿多条高低不同的路径穿过甬道。'),
 (88,79.16,'西门','两列货运构件斜穿深井，远端的两扇门之间留有一条透光缝。'),
 (93,67.0,'巡灯','琥珀色的灯胆由四条铜肋围合。向上仰望，可以看到两侧的转轴和下方的蓝晶透镜。'),
 (94,87.22,'日墙','越过白门后镜头转向右上方，先看见高架和受光的白石立面。'),
 (97,87.94,'拱肩和灯座','拱肩靠近灯冠的一侧收窄，铜叶嵌在竖向石槽里。'),
 (99,88.42,'双层悬扣','上下两枚悬扣跨过横向刻槽，底部的弯钩兜住突出的腰线。'),
 (104,88.68,'远端壁柱','第二跨比第一跨更宽。沿着分缝向东，可以看到圆扣和槽柱的交接。'),
 (107,88.13,'倒悬拱','弧口向上收起，细长的檐口被一座发光灯龛分成两段。'),
 (112,88.91,'东侧廊桥','高架以外是藏在雾中的桥墩、检修平台和层层后退的悬仓。'),
 (119,86.67,'星轮与横桥','悬在桥面以下的石楔对准轮心。横梁背面有两层肋托。'),
 (125,89.67,'挑台','上方桥面连着两端肋座，下方的挑台由多层石托支撑。'),
 (129,90.22,'断桥','从侧面和桥底观察桥头承座、弧形桥腹和远岸的拱券。'),
 (137,93.32,'铜闸','两扇门沿中缝对合。火窗、金属包边和三联气孔排列在上缘。'),
 (145,95.4,'登高坡道','铜轨从坡脚向上延伸，分段面板嵌在两侧肩石之间。'),
 (153,96.4,'坡侧石墙','右墙的方垛向外折转，灯座下方能看到回钩和挑出的腰檐。'),
 (160,97.25,'入口梁架','从坡上回看吊梁和门楣，窄巷连接高架与第一座风口。'),
 (165,99.03,'六联风口','六只铜锥伸向通道，外圈的唇边、轴套和滑槽一层层向后退。'),
 (173,102.74,'铜锥和套筒','从两侧检查铜锥腹肋及滑靴，第四根轴沿套筒内的导槽伸缩。'),
 (181,104.72,'外伸遮檐','风口上方挑出短檐，下面可以看见暗楔、盖钉和芯轴端面。'),
 (185,107.28,'廊尾风口','第六根伸缩铜锥紧靠出口吊梁，弧形护口在伸缩时始终包住轴套。'),
 (190,108.12,'护墙','弯折的锁舌扣在护板上端，护墙外缘排布着帽座与爪架。'),
 (197,106.12,'塌方段','碎石沿导槽散落，断板的表皮和断面保留了不同的厚度。'),
 (203,109.24,'端墙','沿着两根铜轨看向端墙，石翼贴住梁侧，梁箍绕过转角。'),
 (207,110.56,'悬梁','从下方观察桥墩、吊耳及梁底的榫槽，灯托安装在交接处。'),
 (212,111.25,'出口灯架','透镜和轴头夹在两侧支架之间，上方留出一条细长天窗。'),
 (217,112.31,'日光门','站在门槛回望，铜轨向下沉入基座，门外接月光桥。'),
 (220,113.31,'风口塔','月桥入口的风筒上下叠置，铜箍固定在锥头外缘。'),
 (224,116.82,'月桥','桥心由多块石板拼接，两侧肩石上刻有月纹。'),
 (229,119.53,'东悬台','桥面向东收窄，横梁与托臂伸入悬台。'),
 (232,121.81,'井底廊桥','低栏与桥墩沿侧墙铺开，立柱上有成对的横向刻线。'),
 (237,123.87,'月门','两道门券相互套叠，券脚接入升降台支架。'),
 (242,130.72,'升降井','从下往上观察升降台、悬浮货仓和井顶的四瓣月盘。'),
 (250,139.77,'折返走廊','第二段运载带向上折返，内侧有锁石、冷光货箱和带月纹的护板。'),
 (258,146.27,'中枢廊架','廊桥沿斜坡进入中枢，梁架与坡桥在转角处衔接。'),
 (263,149.41,'中央月盘','圆台外侧的金属环由多根梁枋和承托环支撑。'),
 (269,151.27,'天灯','从殿内抬头，凸透镜嵌在圆形转座中央。'),
 (274,153.46,'殿门','两侧石柱向门楣内收，下方石阶展开成门外平台。'),
 (280,155.07,'双刃柱','外庭起始处，双刃分列在镜头两侧。上下承台以铜箍和横销固定。'),
 (287,155.54,'高墙','沿着墙体的竖向分缝，可看到飞脊、扭钉和倒垂的楔石。'),
 (294,156.12,'星璧','层叠的星纹浮雕嵌在花窗之间，向两侧转为斜纹和弧面。'),
 (298,156.82,'月翼','成对弧线沿墙顶展开，尖喙和燕尾形铜饰压住两端。'),
 (307,157.22,'断梁','破口露出墙身的内层石材，双托向水边悬挑。'),
 (311,157.95,'金瀑','沿着临水塔的背面走向堰口，可以看到泄水柱、踏石与瀑布外沿。'),
 (318,158.62,'光门','铜箍包住断板两端，双带形饰边从内侧门框穿过。'),
 (323,159.31,'断阶','引灯沿着残缺的台阶排列，斜坡在门前接入白石侧台。'),
 (329,160.38,'踏面','由下向上观察白阶，阶面浮雕跨过两道石缝。'),
 (333,161.59,'双扉','两扇门上方由尖拱、圆章和石冠收顶，门柱在下端逐级加宽。'),
 (338,162.36,'侧廊','绕到正门后方看连拱、盲窗和支撑结构。'),
 (346,163.02,'下层拱券','下层栈桥承接拱脚，扁拱在中央交接。'),
 (352,163.62,'终门两翼','从两侧观察望楼、塔肋和墙顶的转角扶壁。'),
 (359,73.04,'西港货运','黑曜匣和朱漆天仪分开展示，便于从侧面看清装配关系。'),
 (362,120.4,'东港货运','多组箱体配有不同的合页、锁扣和嵌银。'),
 (368,130.4,'升降井机件','可从各个方向检查悬浮环、喷口、叉环和浅箱。'),
 (374,101.1,'琥珀装置','取下外层光膜，近看围绕晶核布置的三片浮甲、扣环和副爪。'),
 (380,141.24,'回转带','端盖包裹齿圈，横梁连接双列托辊，驱动轴与从动轴分列两端。'),
 (385,72.95,'西港货匣拆装','场景 02 的「拆装 13」控制朱漆匣。银菱嵌在菱托里，外侧的两道银纹扣入锁面。'),
 (391,117.24,'东港货匣拆装','「拆装 14」把东港黑曜匣分成盖板、内胆、铰链、前后扣和嵌银。'),
 (395,73.13,'西港天仪拆装','「拆装 15」可调节晶球、四翼、金属护圈与底部灯座的间距。'),
 (397,131.4,'叉环天仪拆装','「拆装 16」对应升降井的双翼装置。叉形架和上冠分开后，可看清内部晶球。'),
 (399,142.62,'平环天仪拆装','「拆装 17」控制三翼装置。选中同名空物体，在自定义属性里把展开度调至 0 即可合起。')]
CHAPTERS=[
 (2,1,'星港上空'),(36,34,'环港内缘'),(47,61,'星渊下潜'),(60,73,'桥下转向'),
 (66,75,'货运甬道'),(85,94,'雾中高架'),(94,146,'炽金长廊'),(113,224,'月光桥'),
 (124,242,'升降井'),(138.5,250,'折返廊'),(149,259,'中枢殿'),(154+53/60,280,'外庭飞瀑'),(158+29/60,318,'光门断阶')]

def add_assembly(html,folder):
    manifest=folder/'library.json'
    assert manifest.exists(),manifest
    scripts=(HERE/'assembly.glsl').read_text(encoding='utf8')
    library=json.loads(manifest.read_text(encoding='utf8'))
    counts=json.loads((folder/'counts.json').read_text(encoding='utf8'))
    library['primary']=[int(max(c,key=c.get)) for c in counts]
    from route_data import rebased_poses
    library['travel']=rebased_poses()
    model='<script type="application/json" id="meshManifest">'+json.dumps(library,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+'</script>'
    css=(HERE/'assembly.css').read_text(encoding='utf8')+'\n'+(HERE/'flight.css').read_text(encoding='utf8')
    js=(HERE/'assembly.js').read_text(encoding='utf8')+'\n'+(HERE/'flight.js').read_text(encoding='utf8')
    js=js.replace('/*SURFACE_EXAMINE*/',(HERE/'flight_orbit.js').read_text(encoding='utf8'))
    js=js.replace('const viewer=(()=>{',(HERE/'route_overlay.js').read_text(encoding='utf8')+'\nconst viewer=(()=>{')
    panel=(HERE/'assembly.tpl').read_text(encoding='utf8')+'\n'+(HERE/'flight.tpl').read_text(encoding='utf8')
    icons="""
<symbol id="modReset" viewBox="0 0 24 24"><path d="M3 3v6h6M3.4 9a9 9 0 1 1 1 8"/></symbol>
<symbol id="viewfinder" viewBox="0 0 24 24"><path d="M3 8V4h5m8 0h5v4m0 8v4h-5M3 16v4h5"/><circle cx="12" cy="12" r="4.5"/></symbol>
<symbol id="modList" viewBox="0 0 24 24"><path d="M8 5h13M8 12h13M8 19h13M3 5h1M3 12h1M3 19h1"/></symbol>
"""
    launch='<button id="toModel" title="旋转、缩放或单独查看这个构件"><svg><use href="#cube"/></svg>三维查看</button>'
    html=html.replace('<symbol id="cube"',icons+'<symbol id="cube"')
    html=html.replace('@@LOCATE_CSS@@','@@LOCATE_CSS@@\n'+css)
    html=html.replace('@@LOCATE_JS@@','@@LOCATE_JS@@\n'+js)
    html=html.replace('<script type="application/json" id="partNames">',model+'\n'+scripts+'\n'+panel+'\n<script type="application/json" id="partNames">')
    html=html.replace('<button id="copyPart"',launch+'\n  <button id="copyPart"')
    html=html.replace('if(dialog.open||cmp.open||','if(dialog.open||cmp.open||$(\'assembly\').open||')
    html=html.replace('<p>详览第 385','<p>固定构件后，点「三维查看」打开所属构件组。拖动可旋转，滚轮缩放，右键拖动可平移。按 <span class="key">/</span> 单独查看当前物体，按 <span class="key">F</span> 聚焦。可搜索未出现在画面内的其他构件，亦可切换原色、白模和布线。三维查看需要 WebGL 2。</p>\n<p>详览第 385')
    html=html.replace('cmp.open||$(\'assembly\').open||', 'cmp.open||$(\'assembly\').open||$(\'onBoard\').open||')
    html=html.replace('<span class="count" id="runtime">','<button id="openFlight" aria-haspopup="dialog" title="用影片当前机位查看三维模型"><svg><use href="#viewfinder"/></svg>摄影机视图</button><span class="count" id="runtime">')
    return html

def add_locator(html):
    folder=HERE/'data'
    records=json.loads((folder/'parts.json').read_text(encoding='utf8'))
    frames=json.loads((folder/'counts.json').read_text(encoding='utf8'))
    planes=(folder/'planes.txt').read_text(encoding='ascii')
    assert len(planes.splitlines())==len(frames)==400
    best=[[] for _ in records]
    for i,counts in enumerate(frames,1):
        for k,v in counts.items():
            if v>=256:best[int(k)].append((v,i))
    ids=[[] for _ in records]
    for k,entries in enumerate(best):
        if entries:
            min_area=max(256,max(entries)[0]*.014)
            ids[k]=[n for area,n in sorted(entries,key=lambda x:(-x[0],x[1])) if area>=min_area][:12]
    info=json.dumps({'parts':records,'others':ids},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    html=html.replace('@@LOCATE_HTML@@',(HERE/'locate.tpl').read_text(encoding='utf8'))
    html=add_assembly(html,folder)
    for token,name in [('CSS','css'),('JS','js')]:
        html=html.replace('@@LOCATE_'+token+'@@',(HERE/('locate.'+name)).read_text(encoding='utf8'))
    return html.replace('@@PARTS@@',info).replace('@@PLANES@@',planes)

def compose(rows):
    samples=[]
    for row in rows:
        i=row['frame']
        frame=next(x for x in reversed(INDEX) if x[0]<=i)
        samples.append([i,row['name'],row['group'],row['room'],row['lens'],frame[0]])
    assert len(samples)==400 and [r[0] for r in samples]==list(range(1,401))
    assert all(a[0]<b[0] for a,b in zip(INDEX,INDEX[1:]))
    assert all(0<=round((v[1]-2)*60)<9720 for v in INDEX)
    assert {t[2] for t in samples}==set('ABCDEFGH')
    data={'views':samples,'groups':LABELS,'series':INDEX,'chapters':CHAPTERS,'pairs':pairs()}
    html=(HERE/'gallery.html').read_text(encoding='utf-8')
    for token,name in [('CSS','css'),('HTML','tpl'),('JS','js')]:
        html=html.replace('@@PAIR_'+token+'@@',(HERE/('compare.'+name)).read_text(encoding='utf8'))
    assert '@@PAIR' not in html
    assert html.count('@@DATA@@')==1
    page=html.replace('@@DATA@@',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
    page=add_locator(page)
    assert '@@' not in page
    return page


def index_csv(rows):
    result = io.StringIO(newline="")
    writer = csv.writer(result, lineterminator="\r\n")
    writer.writerow(["建筑详览帧号", "区域", "子区", "机位名称", "焦距 mm",
                     "对应飞行段参考帧", "成片秒数", "原片秒数", "图录"])
    labels = {row[0]: row[1] for row in LABELS}
    for row in rows:
        i = row["frame"]
        series = next(v for v in reversed(INDEX) if v[0] <= i)
        flight = round((series[1] - 2.0) * 60) + 1
        writer.writerow([i, labels[row["group"]], series[2], row["name"],
                         row["lens"], flight, f"{(flight-1)/60:.3f}",
                         f"{(flight-1)/60+2:.3f}", f"index.html#view/{i}"])
    return result.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true",
                        help="Regenerate output/index.html and output/机位索引.csv")
    options = parser.parse_args()
    rows = json.loads((OUT / "ViewIndex.json").read_text(encoding="utf-8-sig"))
    result = {
        "index.html": compose(rows).replace("\n", "\r\n").encode("utf-8"),
        "机位索引.csv": index_csv(rows).encode("utf-8-sig"),
    }
    for name, payload in result.items():
        dest = OUT / name
        if options.write:
            dest.write_bytes(payload)
        if not dest.exists() or dest.read_bytes() != payload:
            raise SystemExit(f"{name} differs. Run with --write to regenerate it.")
        print(f"Verified {name} ({len(payload):,} bytes)")


if __name__ == "__main__":
    main()
