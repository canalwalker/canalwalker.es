// visor de fotos (San Pedro)
const g=[...document.querySelectorAll('a.g')];
if(g.length){
  const v=document.createElement('div');v.className='visor';
  v.innerHTML='<img alt=""><p></p><button class="x" aria-label="Cerrar">×</button><button class="a" aria-label="Anterior">‹</button><button class="s" aria-label="Siguiente">›</button>';
  document.body.append(v);let i=0;const im=v.querySelector('img'),cap=v.querySelector('p');
  const show=k=>{i=(k+g.length)%g.length;im.src=g[i].href;const f=g[i].closest('figure');cap.innerHTML=(f&&f.querySelector('figcaption')?f.querySelector('figcaption').innerHTML:'')+' <span style="opacity:.6">· '+(i+1)+' / '+g.length+'</span>';v.classList.add('on')};
  g.forEach((a,k)=>a.addEventListener('click',ev=>{ev.preventDefault();show(k)}));
  v.querySelector('.x').onclick=()=>v.classList.remove('on');
  v.querySelector('.a').onclick=e=>{e.stopPropagation();show(i-1)};
  v.querySelector('.s').onclick=e=>{e.stopPropagation();show(i+1)};
  v.addEventListener('click',e=>{if(e.target===v)v.classList.remove('on')});
  document.addEventListener('keydown',e=>{if(!v.classList.contains('on'))return;if(e.key==='Escape')v.classList.remove('on');if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1)});
}
