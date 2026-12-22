/* Free ladder player. No sign-in, nothing saved. Data: free/questions.js (built by qgen/free/build.py) */
(function(){
  const L="ABCD", STEP=["Easy","Medium 1","Medium 2","Hard 1","Hard 2"];
  function question(box,q,root,done){
    const num=q.type==="num";
    box.innerHTML=`<p class="fl-meta">${q.exam}</p>${q.q?`<div class="fl-q">${q.q}</div>`:""}`+
      (q.img?`<div class="fl-pic big" tabindex="0"><img src="${root}${q.img}" width="${q.w}" height="${q.h}" alt="${q.alt}"></div><button type="button" class="fl-zoom">Swipe the picture sideways, or tap to fit the screen</button>`:"")+
      (num?`<div class="fl-num"><input type="text" inputmode="numeric" autocomplete="off" aria-label="Your answer (a whole number)" placeholder="Number"><button type="button" class="fl-btn">Check</button></div>`
          :`<div class="fl-ops${q.img?" let":""}">${q.o.map((o,i)=>`<button type="button" class="fl-op"><b>${L[i]}</b>${q.img?"":`<span>${o}</span>`}</button>`).join("")}</div>`)+
      `<button type="button" class="fl-show">Show the solution</button><div class="out" aria-live="polite"></div>`;
    const z=box.querySelector(".fl-zoom"),pic=box.querySelector(".fl-pic");
    if(z) z.onclick=()=>{z.textContent=pic.classList.toggle("big")?"Swipe the picture sideways, or tap to fit the screen":"Tap to make the picture bigger"};
    const ops=[...box.querySelectorAll(".fl-op")],inp=box.querySelector("input"),out=box.querySelector(".out"),show=box.querySelector(".fl-show");
    const finish=pick=>{
      const ok=num?pick!==null&&pick===q.a:pick===q.a, shown=pick===null;
      ops.forEach((b,i)=>{b.disabled=true;if(i===q.a)b.classList.add("ok");else if(i===pick)b.classList.add("no")});
      if(inp){inp.disabled=true;box.querySelector(".fl-num .fl-btn").disabled=true}
      show.remove();
      const note=!ok&&!shown&&q.m&&q.m[pick];
      out.innerHTML=`<div class="fl-sol"><h4>${shown?"Solution":ok?"✅ Correct":"Not quite"}</h4><p><b>Answer: ${num?q.a:L[q.a]}</b></p>${note?`<p class="why"><b>Where it went wrong:</b> ${note}</p>`:""}${q.e}</div>`;
      done(ok,out);
    };
    ops.forEach((b,i)=>b.onclick=()=>finish(i));
    if(inp){const go=()=>{const v=inp.value.trim();if(!/^\d+$/.test(v)){inp.focus();return}finish(+v)};box.querySelector(".fl-num .fl-btn").onclick=go;inp.onkeydown=e=>{if(e.key==="Enter")go()}}
    show.onclick=()=>finish(null);
  }
  /* one question at a time, Step 1 to Step 5 */
  function play(el,t,root){
    let i=0,right=0;
    const draw=()=>{
      const q=t.qs[i];
      el.innerHTML=`<div class="fl-card"><div class="fl-steps">${STEP.map((s,k)=>`<div class="fl-st ${k+1<q.step?"done":k+1===q.step?"on":""}">Step ${k+1}<small>${s}</small></div>`).join("")}</div><p class="fl-meta">Question ${i+1} of ${t.qs.length}</p><div class="box"></div></div>`;
      question(el.querySelector(".box"),q,root,(ok,out)=>{
        if(ok)right++;
        const b=document.createElement("button");b.type="button";b.className="fl-btn";b.textContent=i+1<t.qs.length?"Next question →":"See my score";
        b.onclick=()=>{i++;i<t.qs.length?draw():end();el.scrollIntoView({block:"start",behavior:"smooth"})};
        out.appendChild(b);
      });
    };
    const end=()=>{
      el.innerHTML=`<div class="fl-card fl-end"><h3>You got ${right} out of ${t.qs.length}</h3><p>That was a short taste of ${t.name}. The full ${t.chapter} ladder has ${t.concepts} concepts, with your mistakes saved so you can fix them. It's free for early students.</p><div class="fl-row"><a class="fl-btn" href="${root}?app=1">Climb the full ladder →</a><button type="button" class="fl-btn alt">Try this one again</button></div></div>`;
      el.querySelector("button").onclick=()=>{i=0;right=0;draw()};
    };
    draw();
  }
  window.FreeLadder={
    home(el,root){
      const T=window.FREE_LADDERS;
      el.classList.add("fl");
      el.innerHTML=`<div class="fl-tabs" role="group" aria-label="Pick a topic">${T.map((t,k)=>`<button type="button" class="fl-tab" aria-pressed="${!k}">${t.name}</button>`).join("")}</div><div class="fl-play" style="scroll-margin-top:80px"></div><p class="fl-meta fl-more" style="margin:14px 0 0"></p>`;
      const P=el.querySelector(".fl-play"),M=el.querySelector(".fl-more"),B=[...el.querySelectorAll(".fl-tab")];
      const pick=k=>{B.forEach((b,j)=>b.setAttribute("aria-pressed",j===k));play(P,T[k],root);M.innerHTML=`Prefer to see all 10 at once? <a href="${root}free/${T[k].slug}.html" style="color:#0a5aa0;text-decoration:underline">${T[k].name}: questions with solutions</a>`};
      B.forEach((b,k)=>b.onclick=()=>pick(k)); pick(0);
    },
    /* topic pages: the static text is already there for readers and search engines; make each question answerable */
    page(slug,root){
      const t=window.FREE_LADDERS.find(x=>x.slug===slug);
      document.querySelectorAll("[data-q]").forEach(el=>question(el,t.qs[+el.dataset.q],root,()=>{}));
    }
  };
})();
