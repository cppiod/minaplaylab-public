(()=>{'use strict';
const puzzles=window.LUBAN_PUZZLES||[];
const $=id=>document.getElementById(id);
const grid=$('puzzle-grid'),dialog=$('puzzle-dialog');
let family='All',rebuilt=new Set(),active=null,lastFocus=null;
try{const saved=JSON.parse(localStorage.getItem('mina-luban-rebuilt-v1')||'[]');if(Array.isArray(saved))rebuilt=new Set(saved.filter(id=>puzzles.some(p=>p.id===id)))}catch{$('storage-note').textContent='Saved checkmarks could not be read.'}
const make=(tag,text,cls)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e};
function render(){
 const term=$('search').value.trim().toLowerCase(),state=$('progress-filter').value;
 const visible=puzzles.filter(p=>(family==='All'||p.family===family)&&(!term||[p.cn,p.en,p.description,p.family].join(' ').toLowerCase().includes(term))&&(state==='all'||(state==='done')===rebuilt.has(p.id)));
 grid.replaceChildren();
 for(const p of visible){
  const card=make('article',undefined,'puzzle-card');
  const pic=make('button',undefined,'picture-button');pic.type='button';pic.setAttribute('aria-label','Explore '+p.en+' '+p.cn);
  const image=make('img');image.src=p.image;image.alt=p.cn+' — product thumbnail from the booklet-linked maker catalog';image.loading='lazy';image.width=400;image.height=300;pic.append(image);pic.onclick=()=>openPuzzle(p,pic);
  const body=make('div',undefined,'card-body'),meta=make('div',undefined,'card-meta');meta.append(make('span',p.family));if(rebuilt.has(p.id))meta.append(make('span','✓ Rebuilt','done-badge'));
  body.append(meta,make('h3',p.cn),make('p',p.en,'english-name'),make('p',p.description,'card-description'));
  const button=make('button','Explore this lock','card-button');button.type='button';button.onclick=()=>openPuzzle(p,button);body.append(button);card.append(pic,body);grid.append(card);
 }
 $('result-count').textContent=visible.length+' of '+puzzles.length+' documented puzzles';$('progress-label').textContent=rebuilt.size+' of '+puzzles.length+' rebuilt';$('empty').hidden=visible.length>0;
}
function external(text,url,cls){const a=make('a',text,cls);a.href=url;a.target='_blank';a.rel='noopener noreferrer';return a}
function detail(summary){const d=make('details',undefined,'spoiler');d.append(make('summary',summary));return d}
function openPuzzle(p,trigger){
 const three=p.id==='2401',custom=three||p.id==='2407';
 active=p;lastFocus=trigger;$('dialog-family').textContent=p.family;
 const body=$('dialog-body');body.replaceChildren();
 const head=make('div',undefined,'detail-head'),image=make('img');image.src=p.image;image.alt=p.cn+' completed shape';
 const intro=make('div');const title=make('h2',p.cn);title.id='dialog-title';intro.append(make('p',p.en,'eyebrow'),title,make('p',p.description),make('p',three?'3 parts · 4 assembly steps · 3 disassembly steps':p.pieces+' components shown in the booklet'+(p.family==='Cages & hidden pieces'?' (including the ball)':'')+' · '+p.frames+' assembly figures','part-note'));head.append(image,intro);body.append(head);body.append(external('Product thumbnail source',p.imageSource,'source-note'));
 body.append(make('p',three?'Match the closed-window A and the two open-notched bars B and C to the guide. The source video has rounded edges; the drawings simplify them to square edges. Colors and A–C are teaching labels.':p.id==='2407'?'Match all six notch shapes to the new guide before starting. Its A–F labels and solid colors follow the cited video variant; other six-bar locks can have different slots.':'Match your actual notches to the pictured parts. The guide uses letters, not plastic colors. These are booklet-based opening routes, not a physical test of your set.','read-note'));
 const hint=detail('First, a small hint');hint.append(make('p',p.hint));body.append(hint);
 const solution=detail('Reveal the unlocking route');solution.append(make('p',custom?'Use the illustrated disassembly section for the matching video variant. Keep the same orientation and move only the labeled part.':'The booklet shows assembly. To unlock this version, work backward from its final figure and reverse each shown movement. Keep the illustrated orientation.'));
 const ol=make('ol',undefined,'steps');p.steps.forEach(step=>ol.append(make('li',step)));solution.append(ol,make('p','To rebuild: follow the numbered illustrations forward. If a movement does not fit your real piece, stop and compare the video and notch layout. Never force a piece.'));body.append(solution);
 const guide=detail('Open the illustrated guide');const img=make('img',undefined,'guide');img.loading='lazy';
 if(three){
  img.src='/luban-lock/three-bar-guide/01-all-parts.png';img.alt='Three-bar lock: closed-window A and open-notched B and C, one of each';
  guide.append(make('p','三根 / 三通 · 中英双语积木说明书 / Bilingual building guide: All parts → Assembly → Disassembly.'),external('Open the step-by-step illustrated guide / 打开逐步图解','/luban-lock/three-bar-guide/','primary'),img,external('Download printable guide / 下载 PDF','/luban-lock/three-bar-guide/Three-Bar-Building-Guide.pdf'),make('p','Original Mina Play Lab diagrams based on the linked video. Includes arrows on the moving parts and completion checks for A–C. Rounded edges are simplified. Ideal movement paths checked; not physically tested.','source-note'));
 }else if(p.id==='2407'){
  img.src='/luban-lock/six-bar-guide/01-all-parts.png';img.alt='Six-bar lock: all six solid-color parts A–F, each with a different notch pattern';
  guide.append(make('p','中英双语积木说明书 / Bilingual building guide: All parts → Assembly → Disassembly. Compare all six notch shapes first: this guide follows the video version shown in its source.'),external('Open the step-by-step illustrated guide / 打开逐步图解','/luban-lock/six-bar-guide/','primary'),img,external('Download printable guide / 下载 PDF','/luban-lock/six-bar-guide/Six-Bar-LEGO-Style-Instructions.pdf'),make('p','Original Mina Play Lab diagrams, based on the linked six-bar tutorial. Includes movement arrows on each moving part and final A–F completion checks. Paths checked in an ideal model; not physically tested.','source-note'));
 }else{
  img.src=p.guide;img.alt=p.cn+' labeled parts and numbered assembly figures, supplied booklet page '+p.page;
  guide.append(img,external('Open full-size guide image',p.guide),make('p','From the supplied PDF, page '+p.page+', panel '+p.quadrant+'. Read numbered figures forward to build; backward to unlock.','source-note'));
 }
 body.append(guide);
 const video=make('section');video.append(make('h3','Watch the linked tutorial'));
 const actions=make('div',undefined,'video-actions');actions.append(external('Watch on Bilibili',p.video,'primary'),external('Booklet QR catalog entry',p.source));video.append(actions,make('p',three?'This is the three-bar tutorial used for the new illustrated guide. Teaching labels differ from the booklet; compare notch shapes. External provider; playback, login and availability may vary.':p.id==='2407'?'This is the source tutorial used for the new six-bar illustrated guide. The booklet catalog can show a different six-bar variant. External provider; playback, login and availability may vary.':'The video destination was extracted from this puzzle’s entry in the QR-linked catalog. External provider; playback, login and availability may vary. No automatic video loading.','source-note'));body.append(video);
 if(p.id==='2417')body.append(make('p','Name note: the booklet says 笼中取宝; the maker catalog labels its corresponding entry 笼中取锁. Compare its parts and demonstration before proceeding.','source-note'));
 const label=make('label',undefined,'check-label'),check=make('input');check.type='checkbox';check.checked=rebuilt.has(p.id);check.onchange=()=>{check.checked?rebuilt.add(p.id):rebuilt.delete(p.id);try{localStorage.setItem('mina-luban-rebuilt-v1',JSON.stringify([...rebuilt]))}catch{$('storage-note').textContent='Checkmarks cannot be saved in this browser.'}render()};label.append(check,make('span','I took it apart and rebuilt it'));body.append(label);
 if(!dialog.open)dialog.showModal();
}
$('close-dialog').onclick=()=>dialog.close();dialog.addEventListener('close',()=>{active=null;if(lastFocus&&lastFocus.isConnected)lastFocus.focus();else $('search').focus()});
dialog.addEventListener('click',event=>{if(event.target===dialog){const r=dialog.getBoundingClientRect();if(event.clientX<r.left||event.clientX>r.right||event.clientY<r.top||event.clientY>r.bottom)dialog.close()}});
$('search').addEventListener('input',render);$('progress-filter').addEventListener('change',render);
for(const button of document.querySelectorAll('[data-family]'))button.onclick=()=>{family=button.dataset.family;for(const b of document.querySelectorAll('[data-family]')){b.classList.toggle('selected',b===button);b.setAttribute('aria-pressed',String(b===button))}render()};
$('joint-slide').addEventListener('input',event=>{const value=Number(event.target.value);$('tenon').setAttribute('transform','translate('+(value*1.7)+' 0)');$('joint-status').textContent=value===100?'Joined: the tenon fits the mortise.':value===0?'Apart: find the matching shapes.':'Align the projection with the opening.'});
render();
})();
