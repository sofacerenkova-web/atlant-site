<script>{
if(!matchMedia('(prefers-reduced-motion:reduce)').matches&&'IntersectionObserver' in window){
 const sel='.hw-s li,.hw-l,.sh,.pc,.sc,.st,.cs,.tm,.rt,.rc,.sk,.faq,.two>*,.sg3 article,.ph-fr,.bw>*,.fg>div';
 const els=[...document.querySelectorAll(sel)].filter(e=>!e.closest('.hx,#intro'));
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
 els.forEach(e=>{const sib=[...e.parentElement.children].filter(x=>x.matches(sel));e.style.setProperty('--d',Math.min(sib.indexOf(e),6)*80+'ms');e.classList.add('rvi');io.observe(e)});
 document.documentElement.classList.add('rv');
}
}</script>
