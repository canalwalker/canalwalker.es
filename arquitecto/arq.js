// filtro de proyectos
document.querySelectorAll('.chips button').forEach(b=>b.addEventListener('click',()=>{
  document.querySelectorAll('.chips button').forEach(x=>x.classList.toggle('on',x===b));
  const f=b.dataset.f;document.querySelectorAll('.grid .card').forEach(c=>c.hidden=!(f==='*'||c.dataset.cat===f));
}));
// visor de fotos
const g=[...document.querySelectorAll('.gal a.g')];
if(g.length){
  const v=document.createElement('div');v.className='visor';
  v.innerHTML='<img alt=""><button class="x" aria-label="Cerrar">×</button><button class="a" aria-label="Anterior">‹</button><button class="s" aria-label="Siguiente">›</button><span class="n"></span>';
  document.body.append(v);let i=0;const im=v.querySelector('img');
  const show=k=>{i=(k+g.length)%g.length;im.src=g[i].href;im.alt=g[i].querySelector('img').alt;v.querySelector('.n').textContent=(i+1)+' / '+g.length;v.classList.add('on')};
  g.forEach((a,k)=>a.addEventListener('click',ev=>{ev.preventDefault();show(k)}));
  v.querySelector('.x').onclick=()=>v.classList.remove('on');
  v.querySelector('.a').onclick=e=>{e.stopPropagation();show(i-1)};
  v.querySelector('.s').onclick=e=>{e.stopPropagation();show(i+1)};
  v.addEventListener('click',e=>{if(e.target===v)v.classList.remove('on')});
  document.addEventListener('keydown',e=>{if(!v.classList.contains('on'))return;if(e.key==='Escape')v.classList.remove('on');if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1)});
}
