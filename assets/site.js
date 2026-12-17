const get=id=>document.getElementById(id)
get('mode').onclick=()=>{const root=document.documentElement;localStorage.mode=root.dataset.mode=root.dataset.mode==='dark'?'light':'dark'}
function toggle(open){
 get('menu').setAttribute('aria-expanded',String(open))
 get('nav').classList.toggle('show',open)
}
get('menu').onclick=()=>toggle(!get('nav').classList.contains('show'))
document.addEventListener('click',e=>{if(!get('more').contains(e.target))get('more').open=false})
document.addEventListener('keydown',e=>{if(e.key==='Escape'){get('more').open=false;toggle(false)}})
if(get('year'))for(const key of ['year','kind'])get(key).onchange=()=>{
 let n=0
 document.querySelectorAll('[data-year]').forEach(a=>{
 a.hidden=['year','kind'].some(f=>get(f).value&&get(f).value!==a.dataset[f])
 if(!a.hidden)n++
 })
 document.querySelector('[role=status]').textContent=n+' matching '+(n===1?'publication':'publications')
}
