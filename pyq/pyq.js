/* Open past-paper pages: makes each question answerable. Nothing is saved here. */
(function(){
  let done=0,right=0;const bar=document.querySelector(".bar"),sc=document.getElementById("sc");
  const score=ok=>{done++;if(ok)right++;bar.hidden=false;sc.textContent=`${right} right out of ${done}`};
  document.querySelectorAll(".pq:not(.wr)").forEach(el=>{
    const ops=[...el.querySelectorAll(".fl-op")],sol=el.querySelector(".fl-sol"),v=el.querySelector(".v"),inp=el.querySelector("input"),btn=el.querySelector(".fl-num .fl-btn, .chk");let over=false;
    const end=(ok,good,mine)=>{over=true;ops.forEach((b,i)=>{b.disabled=true;b.classList.remove("sel");if(good.includes(i))b.classList.add("ok");else if(mine.includes(i))b.classList.add("no")});if(btn)btn.disabled=true;if(inp)inp.disabled=true;v.textContent=ok?"✅ Correct":"Not quite";sol.open=true;score(ok)};
    if(el.dataset.a!==undefined){const a=+el.dataset.a;ops.forEach((b,i)=>b.onclick=()=>end(i===a,[a],[i]))}
    else if(el.dataset.m){const A=JSON.parse(el.dataset.m);ops.forEach(b=>{b.setAttribute("aria-pressed","false");b.onclick=()=>b.setAttribute("aria-pressed",b.classList.toggle("sel"))});
      btn.onclick=()=>{const s=ops.map((b,i)=>b.classList.contains("sel")?i:-1).filter(i=>i>=0);if(!s.length)return;const h=A.find(x=>x.join()===s.join());end(!!h,h||A[0],s)}}
    else{const R=JSON.parse(el.dataset.r),go=()=>{const x=inp.value.trim().replace(/[−–]/g,"-").replace(/,/g,"");if(x===""||isNaN(+x)){inp.focus();return}end(R.some(r=>+x>=r[0]-1e-9&&+x<=r[1]+1e-9),[],[])};btn.onclick=go;inp.onkeydown=e=>{if(e.key==="Enter")go()}}
    /* looking at the solution first ends the question without counting it */
    sol.addEventListener("toggle",()=>{if(sol.open&&!over){over=true;ops.forEach(b=>b.disabled=true);if(btn)btn.disabled=true;if(inp)inp.disabled=true}});
    el.querySelectorAll(".fl-pic").forEach(p=>{if(+p.firstElementChild.getAttribute("width")>700){p.classList.add("big");p.tabIndex=0;const h=document.createElement("p");h.className="swipe";h.textContent="Swipe the picture sideways to see all of it";p.after(h)}});
  });
})();
