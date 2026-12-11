(()=>{'use strict';
const toggle=document.getElementById('sidebar-toggle');
if(matchMedia('(max-width:700px)').matches)document.body.classList.add('sidebar-closed');
function sync(){toggle.setAttribute('aria-expanded',String(!document.body.classList.contains('sidebar-closed')))}
toggle.addEventListener('click',()=>{document.body.classList.toggle('sidebar-closed');sync()});sync();
document.getElementById('nav-search').addEventListener('input',event=>{const term=event.target.value.trim().toLowerCase();for(const link of document.querySelectorAll('.chapter:not(.intro-link)'))link.hidden=!link.textContent.toLowerCase().includes(term)});
const check=document.querySelector('[data-rebuilt]');
if(check){const key='mina-luban-rebuilt-v1';let saved=[];try{saved=JSON.parse(localStorage.getItem(key)||'[]');if(!Array.isArray(saved))saved=[]}catch{}
check.checked=saved.includes(check.dataset.rebuilt);check.addEventListener('change',()=>{const set=new Set(saved);check.checked?set.add(check.dataset.rebuilt):set.delete(check.dataset.rebuilt);saved=[...set];try{localStorage.setItem(key,JSON.stringify(saved));document.getElementById('save-status').textContent='已保存在此浏览器 / Saved in this browser.'}catch{document.getElementById('save-status').textContent='此浏览器无法保存进度 / Progress could not be saved.'}})}
const slider=document.getElementById('joint-slide');if(slider)slider.addEventListener('input',()=>{document.getElementById('tenon').setAttribute('transform','translate('+(Number(slider.value)*1.7)+' 0)');document.getElementById('joint-status').textContent=slider.value==='100'?'Joined: the tenon fits the mortise.':'Align the projection with the opening.'});
if(location.hash==='#collection')location.replace('/luban-lock/locks/2401/');
})();
