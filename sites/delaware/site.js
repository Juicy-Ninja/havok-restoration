{
const q=(s,r=document)=>[...r.querySelectorAll(s)];
q('.dd').forEach(d=>{const b=d.querySelector('button'),set=o=>{d.classList.toggle('open',o);b.setAttribute('aria-expanded',o)};
b.onclick=()=>set(!d.classList.contains('open'));document.addEventListener('click',e=>{if(!d.contains(e.target))set(false)});d.addEventListener('keydown',e=>{if(e.key==='Escape'){set(false);b.focus()}});d.addEventListener('focusout',e=>{if(e.relatedTarget&&!d.contains(e.relatedTarget))set(false)})});
const bg=document.querySelector('.burger'),m=document.getElementById('mob');bg.onclick=()=>{m.hidden=!m.hidden;bg.setAttribute('aria-expanded',!m.hidden);bg.textContent=m.hidden?'Menu':'Close'};
const CALL='call (302) 587-8754';
q('[data-form]').forEach(f=>f.addEventListener('submit',async e=>{e.preventDefault();const s=f.querySelector('.sent'),b=f.querySelector('button'),say=t=>{s.textContent=t;s.hidden=false};
if(!f.dataset.to)return say('This form is not connected yet, so nothing was sent. For help now, '+CALL+'.');
const k=document.querySelector('.pick [aria-pressed=true]'),d={...Object.fromEntries(new FormData(f)),page:location.pathname};if(k&&!d.damage)d.damage=k.textContent.trim();
b.disabled=true;try{const r=await fetch(f.dataset.to,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)});if(!r.ok)throw 0;f.reset();say('We have your request. A crew member will call you back. If it gets worse, '+CALL+'.')}catch{say('That did not go through. Please '+CALL+'.')}b.disabled=false}));
}
