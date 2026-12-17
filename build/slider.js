<script>{
const A='<svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg>',B='<svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg>';
const mq=matchMedia('(max-width:760px)');
document.querySelectorAll('[data-hs]').forEach(el=>{
 const always=el.dataset.hs==='all';
 const nav=document.createElement('div');nav.className='hs-nav';nav.innerHTML='<button type="button" aria-label="Назад">'+A+'</button><div class="hs-bar"><i></i></div><span class="hs-ct"></span><button type="button" aria-label="Вперёд">'+B+'</button>';
 el.after(nav);const [p,n]=nav.querySelectorAll('button'),bar=nav.querySelector('i'),ct=nav.querySelector('.hs-ct');
 const step=()=>{const c=el.children[0];return c?c.getBoundingClientRect().width+18:el.clientWidth*.8};
 p.onclick=()=>el.scrollBy({left:-step(),behavior:'smooth'});n.onclick=()=>el.scrollBy({left:step(),behavior:'smooth'});
 let raf=0;const upd=()=>{raf=0;const on=always||mq.matches;el.classList.toggle('hs',on);const max=el.scrollWidth-el.clientWidth;nav.hidden=!on||max<4;if(nav.hidden)return;
  const r=el.clientWidth/el.scrollWidth;bar.style.width=(r*100)+'%';bar.style.transform='translateX('+(el.scrollLeft/el.scrollWidth/r*100)+'%)';
  p.disabled=el.scrollLeft<4;n.disabled=el.scrollLeft>max-4;const N=el.children.length,i=Math.min(N,Math.round(el.scrollLeft/Math.max(1,max)*(N-1))+1);ct.textContent=String(i).padStart(2,'0')+' / '+String(N).padStart(2,'0')};
 el.addEventListener('scroll',()=>{raf||(raf=requestAnimationFrame(upd))},{passive:true});addEventListener('resize',upd);mq.addEventListener('change',upd);upd();addEventListener('load',upd);
});
}</script>
