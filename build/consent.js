<script>{
const K='atl-ck',get=()=>{try{return localStorage.getItem(K)}catch(e){return null}},set=v=>{try{localStorage.setItem(K,v)}catch(e){}};
const box=document.getElementById('ckb');
const maps=()=>document.querySelectorAll('.ymap').forEach(m=>{const f=m.querySelector('iframe[data-src]');if(f){f.src=f.dataset.src;f.removeAttribute('data-src')}m.classList.add('on')});
const v=get();if(v==='all')maps();else if(!v&&box)box.hidden=false;
box&&box.addEventListener('click',e=>{const b=e.target.closest('[data-ck]');if(!b)return;set(b.dataset.ck);box.hidden=true;if(b.dataset.ck==='all')maps()});
document.querySelectorAll('.ymap-on').forEach(b=>{const go=e=>{e.preventDefault();e.stopPropagation();set('all');if(box)box.hidden=true;maps()};b.addEventListener('click',go);b.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' ')go(e)})});
document.querySelectorAll('[data-cookie-reset]').forEach(a=>a.addEventListener('click',()=>{try{localStorage.removeItem(K)}catch(e){}if(box)box.hidden=false}));
document.querySelectorAll('form[data-f]').forEach(f=>f.addEventListener('submit',e=>{const c=f.querySelector('.cns input');if(c&&!c.checked){e.preventDefault();e.stopImmediatePropagation();f.querySelector('.cns').classList.add('err')}},true));
document.querySelectorAll('.cns input').forEach(i=>i.addEventListener('change',()=>i.closest('.cns').classList.remove('err')));
}</script>