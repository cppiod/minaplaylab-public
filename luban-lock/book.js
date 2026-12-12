(()=>{'use strict';
const toggle=document.getElementById('sidebar-toggle');
const mobile=matchMedia('(max-width:900px)');
const sidebar=document.getElementById('book-sidebar');
const backdrop=document.createElement('button');backdrop.className='lock-menu-backdrop';backdrop.setAttribute('aria-label','Close lock list');backdrop.tabIndex=-1;document.body.append(backdrop);
const close=document.createElement('button');close.className='lock-menu-close';close.type='button';close.textContent='✕ Close / 关闭';sidebar.prepend(close);
function setOpen(open,focus=false){document.body.classList.toggle('sidebar-closed',!open);document.body.classList.toggle('sidebar-open',open);toggle.setAttribute('aria-expanded',String(open));if(focus)(open?close:toggle).focus()}
toggle.setAttribute('aria-label','Choose a lock / 选择鲁班锁');
toggle.innerHTML='☰ <span>Choose a lock / 选择锁</span>';
toggle.addEventListener('click',()=>setOpen(toggle.getAttribute('aria-expanded')!=='true',mobile.matches));
close.addEventListener('click',()=>setOpen(false,true));backdrop.addEventListener('click',()=>setOpen(false,true));
document.addEventListener('keydown',event=>{if(event.key==='Escape'&&mobile.matches)setOpen(false,true)});
sidebar.addEventListener('click',event=>{if(mobile.matches&&event.target.closest('a'))setOpen(false)});
document.querySelectorAll('[data-open-lock-list]').forEach(button=>button.addEventListener('click',()=>setOpen(true,true)));
mobile.addEventListener('change',()=>setOpen(!mobile.matches));setOpen(!mobile.matches);
document.getElementById('nav-search').addEventListener('input',event=>{const term=event.target.value.trim().toLowerCase();for(const link of document.querySelectorAll('.chapter:not(.intro-link)'))link.hidden=!link.textContent.toLowerCase().includes(term)});
const check=document.querySelector('[data-rebuilt]');
if(check){const key='mina-luban-rebuilt-v1';let saved=[];try{saved=JSON.parse(localStorage.getItem(key)||'[]');if(!Array.isArray(saved))saved=[]}catch{}
check.checked=saved.includes(check.dataset.rebuilt);check.addEventListener('change',()=>{const set=new Set(saved);check.checked?set.add(check.dataset.rebuilt):set.delete(check.dataset.rebuilt);saved=[...set];try{localStorage.setItem(key,JSON.stringify(saved));document.getElementById('save-status').textContent='已保存在此浏览器 / Saved in this browser.'}catch{document.getElementById('save-status').textContent='此浏览器无法保存进度 / Progress could not be saved.'}})}
const slider=document.getElementById('joint-slide');if(slider)slider.addEventListener('input',()=>{document.getElementById('tenon').setAttribute('transform','translate('+(Number(slider.value)*1.7)+' 0)');document.getElementById('joint-status').textContent=slider.value==='100'?'Joined: the tenon fits the mortise.':'Align the projection with the opening.'});

})();
