"""Generate accessible static chapters for the documented Luban collection."""
from pathlib import Path
import json,re
from html import escape as e

ORDER=[('2401',1,'先练习三个方向与最后落位。'),('2415',1,'三件结构，先观察外框与槽口。'),('2409',1,'三件结构，需要留意转动方向。'),('2407',2,'六根槽型不同，练习认件与顺序。'),('2402',2,'观察六片的转角与相互约束。'),('2421',2,'先组合两组三件，再合拢。'),('2398',2,'六件球壳，需要对齐曲面。'),('2404',2,'六件球体，留意交叉方向。'),('2406',2,'六片围合，注意内部小球。'),('2413',2,'六件相连，需要多步调整。'),('2412',3,'九件嵌套，先分清内外层。'),('2400',3,'九根交错，按层记录顺序。'),('2403',3,'直杆与花瓣件混合，注意方向。'),('2419',3,'十二件方形结构，内部通道隐藏。'),('2411',3,'十二件曲面结构，容易混淆方向。'),('2418',3,'十二件桶形结构，需要保持框架。'),('2414',3,'十二件异形外壳，注意内部滑动件。'),('2408',3,'十二件球体，需要辨认不同曲面与骨架。'),('2405',4,'笼架与小球结合，需要追踪内部空间。'),('2417',4,'内部藏件与外笼结合，需要分阶段拆装。'),('2399',4,'十二根形成多层窗口，顺序较长。'),('2416',4,'十五根多层交错，重复件多。'),('2410',4,'十九件核心结构，认件与空间关系更复杂。'),('2420',4,'二十四根密集交错，需要逐层管理部件。')]
LEVEL={1:'入门 / Beginner',2:'基础挑战 / Developing',3:'进阶 / Intermediate',4:'高阶 / Advanced'}
GUIDES={'2401':('three-bar-guide','Three-Bar-Building-Guide.pdf'),'2407':('six-bar-guide','Six-Bar-LEGO-Style-Instructions.pdf'),'2415':('walled-city-guide','Walled-City-Building-Guide-v4.pdf')}

def sidebar(puzzles,current):
 links=['<a class="chapter intro-link '+('active' if current=='intro' else '')+'" '+('aria-current="page"' if current=='intro' else '')+' href="/luban-lock/">介绍 / Introduction</a>']
 for level in LEVEL:
  links.append(f'<h3>{LEVEL[level]}</h3>')
  for n,(id,tier,_) in enumerate(ORDER,1):
   if tier!=level:continue
   p=puzzles[id];active=current==id
   links.append(f'<a class="chapter {"active" if active else ""}" {"aria-current=page" if active else ""} href="/luban-lock/locks/{id}/"><span class="chapter-number">{n:02d}</span><span>{e(p["cn"])}<small>{e(p["en"])}</small></span></a>')
 return '<aside class="book-sidebar" id="book-sidebar"><a class="sidebar-home" href="/">🌻 Mina Play Lab</a><h2>鲁班锁学习手册<br><span lang="en">Luban Lock Guide</span></h2><p class="sidebar-note">24 款 · 由易到难<br>24 documented locks</p><label class="nav-search">查找 / Find a lock<input type="search" id="nav-search" placeholder="名称 / Name" autocomplete="off"></label><nav aria-label="介绍与鲁班锁列表">'+''.join(links)+'</nav><p class="sidebar-note">难度为学习建议，并非统一评级。<br>Suggested learning order.</p></aside>'

def shell(puzzles,current,title,description,content):
 return f'''<!doctype html><html lang="zh-Hans"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} · Mina Play Lab</title><meta name="description" content="{e(description)}"><link rel="stylesheet" href="/luban-lock/style.css"><link rel="stylesheet" href="/luban-lock/book.css?v=20261212-gallery"><script src="/luban-lock/book.js?v=20261212-gallery" defer></script></head><body class="lockbook"><a class="skip" href="#chapter-main">跳到内容 / Skip to content</a><header class="book-top"><button id="sidebar-toggle" aria-controls="book-sidebar" aria-expanded="true">☰ <span>目录 / Chapters</span></button><a href="/luban-lock/">鲁班锁 · Luban Lock Lab</a><a href="/">Mina Play Lab ↗</a></header>{sidebar(puzzles,current)}<main id="chapter-main" tabindex="-1">{content}</main><footer class="book-footer"><a href="/contact.html">Contact</a><a href="/about.html">About</a><a href="/privacy.html">Privacy</a></footer></body></html>'''

def generate(root):
 puzzles={p['id']:p for p in json.loads((root/'puzzles.json').read_text(encoding='utf-8'))}
 assert set(puzzles)=={x[0] for x in ORDER}
 intro=(Path(__file__).parent/'templates/luban-intro.html').read_text(encoding='utf-8')
 cards=[]
 for n,(id,tier,_) in enumerate(ORDER,1):
  p=puzzles[id]
  cards.append(f'<a class="lock-picker-card" href="/luban-lock/locks/{id}/"><img src="/luban-lock/{e(p["image"])}" alt="" width="400" height="300" loading="lazy"><span class="picker-name">{n:02d} · {e(p["cn"])}</span><span class="picker-en">{e(p["en"])}</span></a>')
 gallery='<section class="lock-picker" id="collection" aria-labelledby="lock-picker-title"><h2 id="lock-picker-title">Choose your lock / 选择鲁班锁</h2><p>Tap a picture to open its guide. / 点击图片查看对应教程。</p><div class="lock-picker-grid">'+''.join(cards)+'</div><p class="source-note">24 documented locks · Listed in suggested learning order. 难度仅为学习建议。</p></section>'
 intro=intro.replace('{{LOCK_GALLERY}}',gallery)
 intro+='<section class="start-learning"><h2>开始探索 / Start learning</h2><a class="primary" href="/luban-lock/locks/2401/">01 · 三通 / 三根 →</a><p>套装标称 25 款，但现有手册与目录仅确认 24 款。本列表保留这 24 款，待确认后再补齐。</p></section>'
 (root/'index.html').write_text(shell(puzzles,'intro','Luban Lock - Mortise and Tenon Joint','认识鲁班、榫卯与鲁班锁，按建议难度探索 24 款已确认的锁。',intro),encoding='utf-8')
 for n,(id,tier,reason) in enumerate(ORDER,1):
  p=puzzles[id];custom=id in GUIDES;guide,pdf=GUIDES.get(id,('',''))
  content=f'<article class="lock-chapter"><p class="chapter-kicker">LOCK {n:02d} / 24 · {LEVEL[tier]}</p><section class="lock-heading"><img class="lock-thumb" src="/luban-lock/{e(p["image"])}" alt="{e(p["cn"])} 完成外形" width="400" height="300"><div><h1>{e(p["cn"])}</h1><p class="lock-en">{e(p["en"])}</p><p>{e(p["description"])}</p><p class="difficulty-reason">建议难度：{LEVEL[tier]}<br>{reason}</p><a class="primary" href="{e(p["video"])}" target="_blank" rel="noopener noreferrer">▶ 英文视频教程 / Watch English video ↗</a><p class="source-note">{p["pieces"]} 个部件（按手册记录，可能含内部小球） · 颜色不代表部件编号</p></div></section>'
  content+=f'<a class="english-video-qr" href="{e(p["video"])}" target="_blank" rel="noopener noreferrer"><img src="/luban-lock/assets/video-qr-{id}.png" alt="{e(p["cn"])}英文视频二维码 / English tutorial QR code" width="160" height="160" loading="lazy"><span>扫码或点击查看英文视频<br>Scan or tap for the English tutorial</span></a>'
  content+='<section class="chapter-guide"><h2>逐步图解 / Illustrated guide</h2>'
  if custom:
   html=(root/guide/'index.html').read_text(encoding='utf-8')
   sections=re.search(r'(<section id="parts">.*)</footer>',html,re.S)
   gallery=sections.group(1).split('<footer>')[0]
   gallery=re.sub(r'(href|src)="(?!https?:|/|#)([^"]+)"',lambda m:f'{m[1]}="/luban-lock/{guide}/{m[2]}"',gallery)
   note='活动扣修正版：A 为视频配件 1（黄色），B 为配件 2（绿色），两件形状相同；C 为完整外框。装入前手动收起活动扣，B 斜放扣成十字，再按视频姿态旋转外框锁定。解锁的关键是 旋转产生的离心作用：相对旋转的外框，活动扣沿通道向外滑动，让开十字连接。角度和内部结构为示意，未实物验证。 / Revised retractable-latch guide: retract both latches, insert A, place B obliquely, engage the cross, then spin C as shown to lock. To unlock, spin in the demonstrated orientation: centrifugal action in the spinning frame moves the catches outward along their channels to clear the joint. Schematic angles and internals; not physically tested.' if id=='2415' else '请先核对槽型；视频圆角可能以直角简化。A–C / A–F 为教学编号。理想模型已检查移动路径，尚未实物验证。'
   if id=='2409':note='好汉锁：第三件 C 向上转动 90° 后退出；装入时先推至平齐，再向下转动 90° 锁定。本指南保留原手册部件与连接图，按新视频编排中英双语步骤，未实物验证。 / Hero Lock: turn movable C upward 90° to release; insert it flush and turn downward 90° to lock. Original booklet joint diagrams with video-checked bilingual instructions; not physically tested.'
   if id=='2415':content+='<aside class="order-note"><h3>解锁关键：活动扣与离心力</h3><p><strong>旋转 → 离心作用 → 活动扣沿通道滑动让位 → 解开中央十字。</strong></p><p>握住外框，按视频姿态旋转。在随外框旋转的参考系中，离心力是向外的表观力，使可滑动的活动扣移到让位位置。必须先让活动扣解除阻挡，再分开两根木条。</p><p lang="en"><strong>Spin → centrifugal action → catches slide clear → disengage the cross.</strong> In the spinning frame, centrifugal force is an outward apparent force. Release the movable catches before separating the bars.</p></aside>'
   credit='原配套手册图；Mina Play Lab 中英双语说明与排版，图解参考视频见原指南；上方提供英文教程。' if id=='2409' else 'Mina Play Lab 原创建图与排版，图解参考视频见原指南；上方提供英文教程。颜色与字母为教学标记。'
   intro='全部部件 → 组装 → 拆解。对照图中部件与操作说明。' if id=='2409' else '全部部件 → 组装 → 拆解。箭头位于移动部件上。'
   content+=f'<p>{intro}</p><p class="source-note">{note}</p><nav class="guide-jumps" aria-label="图解章节"><a href="#parts">全部部件 / Parts</a><a href="#assembly">组装 / Assembly</a><a href="#disassembly">拆解 / Disassembly</a><a href="/luban-lock/{guide}/{pdf}" download>下载 PDF</a></nav>'+gallery+f'<p class="source-note">{credit}</p>'
  else:
   content+=f'<p>以下为清晰版配套手册图解：先认部件，再按图中编号组装；拆解时从最后一步反向操作。<br>Clearer booklet diagrams: identify the parts, then follow the numbered assembly figures. Reverse the sequence to disassemble.</p><a href="/luban-lock/{e(p["guide"])}" target="_blank" rel="noopener noreferrer" aria-label="{e(p["cn"])}：打开原尺寸图解 / Open full-size guide"><img class="booklet-guide" src="/luban-lock/{e(p["guide"])}" alt="{e(p["cn"])}：部件与编号组装步骤" width="{p["guideWidth"]}" height="{p["guideHeight"]}" loading="lazy"></a><p class="source-note">来源：用户提供的《鲁班锁.pdf》第 {p["guidePage"]} 页。点图查看原尺寸大图。<br>Source: supplied instruction PDF, page {p["guidePage"]}. Select the image to view it at full size.</p><h3>拆解提示 / Disassembly notes</h3><ol>'+''.join('<li>'+e(s)+'</li>' for s in p['steps'])+'</ol>'
  content+='</section><label class="chapter-check"><input type="checkbox" data-rebuilt="'+id+'"> 我已拆解并复原 / I took it apart and rebuilt it</label><p id="save-status" role="status"></p><nav class="chapter-pager" aria-label="前后章节">'
  previous=ORDER[n-2][0] if n>1 else None;following=ORDER[n][0] if n<len(ORDER) else None
  content+=f'<a href="/luban-lock/locks/{previous}/">← {e(puzzles[previous]["cn"])}</a>' if previous else '<a href="/luban-lock/">← 介绍 / Introduction</a>'
  if following:content+=f'<a href="/luban-lock/locks/{following}/">{e(puzzles[following]["cn"])} →</a>'
  content+='</nav></article>'
  dest=root/'locks'/id;dest.mkdir(parents=True,exist_ok=True)
  (dest/'index.html').write_text(shell(puzzles,id,p['cn']+' · 视频与逐步图解',p['cn']+'鲁班锁：视频教程、部件与组装拆解图解。',content),encoding='utf-8')

if __name__=='__main__':generate(Path(__file__).resolve().parents[1]/'luban-lock')
