
/* r33 mobile (build/mobile.js, appended to site.js): dots under every swipe rail, and a gentle hero parallax on phones */
(function(){
  const MQ=matchMedia('(max-width:640px)'),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
  function rails(){
    if(!MQ.matches)return;
    document.querySelectorAll('main .g2,main .g3,main .g4,main .prob2,main .prob3,main .news-strip,main .cell-grid,main .pfeats,main .people,main .gal').forEach(r=>{
      if(r.dataset.rail||getComputedStyle(r).display!=='flex'||getComputedStyle(r).overflowX!=='auto')return;
      const k=[...r.children].filter(c=>c.offsetWidth>0);if(k.length<2)return;r.dataset.rail=1;
      const d=document.createElement('div');d.className='rail-dots';d.setAttribute('aria-hidden','true');
      k.forEach((c,i)=>{const b=document.createElement('i');d.appendChild(b)});r.after(d);
      const dots=[...d.children];let raf=0;
      const up=()=>{raf=0;const x=r.scrollLeft,max=r.scrollWidth-r.clientWidth;let i=0,best=1e9;
        k.forEach((c,j)=>{const v=Math.abs(c.offsetLeft-r.offsetLeft-20-x);if(v<best){best=v;i=j}});if(max>0&&x>=max-4)i=k.length-1;
        dots.forEach((b,j)=>b.classList.toggle('on',j===i))};
      r.addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(up)},{passive:true});up();
      // cards revealed as they slide in, not only when the rail enters the page
      k.forEach(c=>c.classList.add('in'));
    });
  }
  function parallax(){
    if(RM)return;const hero=document.querySelector('main .hero');if(!hero)return;
    const fx=hero.querySelector('canvas.fx'),wr=hero.querySelector('.wrap');let raf=0;
    const up=()=>{raf=0;if(!MQ.matches){if(fx)fx.style.transform='';if(wr)wr.style.transform=wr.style.opacity='';return}
      const h=hero.offsetHeight,y=Math.min(scrollY,h);if(fx)fx.style.transform=`translate3d(0,${y*.35}px,0)`;
      if(wr){wr.style.transform=`translate3d(0,${y*.12}px,0)`;wr.style.opacity=String(Math.max(0,1-y/(h*.9)))}};
    addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(up)},{passive:true});up();
  }
  // short gradient phrases in a hero heading never break mid-phrase
  const nw=()=>document.querySelectorAll('.hero h1 .grad').forEach(g=>{const t=g.textContent.trim();if(t.length<=14){g.classList.add('nw');return}
    // longer phrases: keep the last two words together when they fit on one line
    if(g.children.length||!MQ.matches)return;const m=t.match(/^(.*\s)(\S+\s\S+)$/);if(!m)return;const h=g.closest('h1'),h0=h.offsetHeight;
    g.innerHTML='';g.append(m[1]);const s=document.createElement('span');s.className='nw';s.textContent=m[2];g.append(s);
    if(s.getBoundingClientRect().width>h.clientWidth||h.offsetHeight>h0){g.textContent=t}});
  const go=()=>{nw();rails();parallax()};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
  MQ.addEventListener&&MQ.addEventListener('change',rails);
})();
/* r33 mobile footer: each link group (a heading and its links) folds open on tap */
(function(){
  const go=()=>{document.querySelectorAll('footer .foot > div:not(.brand)').forEach(col=>{
    if(col.dataset.fg)return;col.dataset.fg=1;const kids=[...col.children];let g=null,fl=null;
    kids.forEach(k=>{if(k.tagName==='H5'){g=document.createElement('div');g.className='fgrp';fl=document.createElement('div');fl.className='fl';
        k.setAttribute('role','button');k.tabIndex=0;g.append(k,fl);col.appendChild(g);
        const t=()=>{const o=g.classList.toggle('open');k.setAttribute('aria-expanded',o)};k.setAttribute('aria-expanded','false');
        k.addEventListener('click',()=>{if(matchMedia('(max-width:640px)').matches)t()});k.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&matchMedia('(max-width:640px)').matches){e.preventDefault();t()}})}
      else if(fl)fl.appendChild(k)});
    col.classList.add('fcol')})};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
/* r33 mobile glossary: on phones one letter shows at a time; the letter row is a swipeable tab bar */
(function(){
  const go=()=>{const sec=document.getElementById('glossary');if(!sec||sec.dataset.gl)return;const az=sec.querySelector('.az');if(!az)return;sec.dataset.gl=1;
    const groups=[];az.querySelectorAll('a[href^="#g-"]').forEach(a=>{const h=document.getElementById(a.getAttribute('href').slice(1));if(!h)return;
      const g=document.createElement('div');g.className='glg';h.before(g);g.appendChild(h);let n=g.nextElementSibling;
      while(n&&!(n.id&&n.id.startsWith('g-'))&&n.classList.contains('gloss')){const x=n.nextElementSibling;g.appendChild(n);n=x}groups.push([a,g])});
    const MQ=matchMedia('(max-width:640px)');
    const pick=i=>{groups.forEach(([a,g],j)=>{a.classList.toggle('on',j===i);g.classList.toggle('on',j===i)});
      const a=groups[i][0];az.scrollTo({left:a.offsetLeft-az.offsetLeft-20,behavior:'smooth'})};
    groups.forEach(([a],i)=>a.addEventListener('click',e=>{if(!MQ.matches)return;e.preventDefault();pick(i);
      const y=az.getBoundingClientRect().top+scrollY-80;if(scrollY>y)scrollTo({top:y,behavior:'smooth'})}));
    const sync=()=>sec.classList.toggle('gl-tabs',MQ.matches);sync();MQ.addEventListener&&MQ.addEventListener('change',sync);
    const h=location.hash.match(/^#g-(\w)/);pick(Math.max(0,h?groups.findIndex(([a])=>a.getAttribute('href')==='#g-'+h[1]):0));
  };
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
/* r33 mobile timelines: an era bar shows one era at a time (NoC history milestones); long lists show six entries, then "Show all" */
(function(){
  const go=()=>{
    document.querySelectorAll('main .trend-grid').forEach(gr=>{const k=[...gr.children].filter(c=>c.classList.contains('tl-card'));if(k.length<4||gr.dataset.tabs)return;gr.dataset.tabs=1;
      const bar=document.createElement('div');bar.className='tl-tabs';bar.setAttribute('role','tablist');
      const pick=i=>{k.forEach((c,j)=>c.classList.toggle('on',j===i));[...bar.children].forEach((b,j)=>{b.classList.toggle('on',j===i);b.setAttribute('aria-selected',j===i)});
        const b=bar.children[i];bar.scrollTo({left:b.offsetLeft-bar.offsetLeft-20,behavior:'smooth'})};
      k.forEach((c,i)=>{const t=c.querySelector('.tag');const b=document.createElement('button');b.type='button';b.setAttribute('role','tab');
        b.textContent=t?t.textContent.split('·')[0].trim():String(i+1);b.addEventListener('click',()=>{pick(i);const y=bar.getBoundingClientRect().top+scrollY-80;if(scrollY>y)scrollTo({top:y,behavior:'smooth'})});bar.appendChild(b)});
      gr.before(bar);gr.classList.add('tabbed');pick(0)});
    document.querySelectorAll('main ol.srcs, main ol.tline').forEach(ol=>{if(ol.closest('.tabbed')||ol.dataset.clip)return;const n=ol.children.length;if(n<=8)return;ol.dataset.clip=1;ol.classList.add('clip');
      const b=document.createElement('button');b.type='button';b.className='btn btn-ghost btn-sm clip-more';b.textContent='Show all '+n;
      b.addEventListener('click',()=>{const o=ol.classList.toggle('open');b.textContent=o?'Show fewer':'Show all '+n;if(!o){const y=ol.getBoundingClientRect().top+scrollY-90;if(scrollY>y)scrollTo({top:y})}});ol.after(b)});
  };
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
