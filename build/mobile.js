
/* r33/r34 mobile (build/mobile.js, appended to site.js by content.js()). Phones only (<=640 px); desktop and tablet are untouched.
   - rails: card groups become full-width slides that advance on their own (pausing while touched), with tappable progress dots,
     and the parts of every slide (heading, picture, text, link) are lined up across the slides
   - hero parallax, folding footer, glossary letter tabs, NoC-history era tabs, "Show all" for long lists */
(function(){
  const MQ=matchMedia('(max-width:640px)'),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const ready=f=>{if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',f);else f()};
  const RAILS='main .g2,main .g3,main .g4,main .prob2,main .prob3,main .news-strip,main .cell-grid.card,main .pfeats,main .people,main .gal,footer .recog ul';
  const AUTO=6500,HOLD=12000;
  const rails=[];

  function isRail(r){
    if(r.dataset.rail)return false;
    const k=[...r.children].filter(c=>c.nodeType===1&&!c.classList.contains('rail-dots'));
    if(k.length<2)return false;
    if(r.matches('.g2,.g3,.g4,.prob2,.prob3,.news-strip')&&!k.every(c=>c.classList.contains('card')||c.classList.contains('film-wrap')))return false;
    if(r.closest('.m-rail'))return false;
    return true;
  }

  // line up the parts of the slides: the n-th part of every slide gets the height of the tallest n-th part
  function align(r){
    const s=[...r.children].filter(c=>!c.classList.contains('rail-dots'));
    s.forEach(c=>[...c.children].forEach(x=>x.style.minHeight=''));
    if(!MQ.matches||r.classList.contains('m-people'))return;
    const parts=s.map(c=>[...c.children].filter(x=>getComputedStyle(x).position!=='absolute'&&x.offsetHeight>0));
    const n=parts[0].length;if(!parts.every(p=>p.length===n))return;
    for(let i=0;i<n-1;i++){   // the last part (usually the link) sits at the bottom instead
      const h=Math.max(...parts.map(p=>p[i].getBoundingClientRect().height));parts.forEach(p=>{p[i].style.minHeight=h+'px'});
    }
  }

  function mount(r){
    r.dataset.rail=1;r.classList.add('m-rail');
    if(r.matches('.people'))r.classList.add('m-people');
    const slides=()=>[...r.children].filter(c=>c.offsetWidth>0);
    const per=()=>r.classList.contains('m-people')?2:1;
    const pages=()=>Math.ceil(slides().length/per());
    const off=i=>{const s=slides(),t=s[Math.min(s.length-1,i*per())];return t?t.offsetLeft-s[0].offsetLeft:0};
    const bar=document.createElement('div');bar.className='rail-dots';
    for(let i=0;i<pages();i++){const b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Show '+(i+1)+' of '+pages());
      b.innerHTML='<i></i>';b.addEventListener('click',()=>{hold();go(i)});bar.appendChild(b)}
    r.after(bar);
    let cur=-1,until=0,vis=false,t=0;
    const page=()=>{let best=0,d=1e9;for(let i=0;i<pages();i++){const x=Math.abs(off(i)-r.scrollLeft);if(x<d){d=x;best=i}}return best};
    const paint=p=>{[...bar.children].forEach((b,j)=>b.classList.toggle('on',j===p));const i=bar.children[p]&&bar.children[p].firstChild;
      if(i){i.style.animation='none';void i.offsetWidth;i.style.animation=''}};
    const mark=()=>{const p=page();if(p!==cur){cur=p;paint(p)}};
    const go=i=>{r.scrollTo({left:off(i),behavior:RM?'auto':'smooth'});cur=i;paint(i);sched()};
    const live=()=>MQ.matches&&!RM&&vis&&!document.hidden&&pages()>1&&Date.now()>=until;
    const sched=()=>{clearTimeout(t);bar.classList.toggle('run',live());if(!live()){t=setTimeout(()=>{if(live()){paint(cur);sched()}else sched()},1000);return}
      t=setTimeout(()=>{if(live())go((page()+1)%pages());else sched()},AUTO)};
    const hold=()=>{until=Date.now()+HOLD;bar.classList.remove('run');sched()};
    ['pointerdown','touchstart','wheel'].forEach(e=>r.addEventListener(e,hold,{passive:true}));
    let raf=0;r.addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;mark()})},{passive:true});
    new IntersectionObserver(es=>{const v=es[0].intersectionRatio>=.55;if(v&&!vis){vis=true;paint(page());sched()}else vis=v},{threshold:[0,.55,1]}).observe(r);
    r.querySelectorAll('.rv').forEach(c=>c.classList.add('in'));
    mark();sched();
    rails.push({align:()=>align(r)});
  }

  function setup(){
    if(!MQ.matches)return;
    document.querySelectorAll(RAILS).forEach(r=>{if(isRail(r)&&getComputedStyle(r).overflowX==='auto')mount(r)});
    const al=()=>rails.forEach(x=>x.align());al();
    if(document.fonts&&document.fonts.ready)document.fonts.ready.then(al);
    addEventListener('load',al);let t=0;addEventListener('resize',()=>{clearTimeout(t);t=setTimeout(al,200)});
  }

  // short gradient phrases in a hero heading never break mid-phrase; longer ones keep their last two words together when that adds no line
  function nw(){document.querySelectorAll('.hero h1 .grad').forEach(g=>{
    if(MQ.matches&&!g.children.length)g.textContent=g.textContent.replace(/(^|\s)(\S{1,3}) (?=\S)/g,'$1$2\u00a0');   // a short word never sits alone on a line
    const t=g.textContent.trim();if(t.length<=14){g.classList.add('nw');return}
    if(g.children.length||!MQ.matches)return;const m=t.match(/^(.*\s)(\S+\s\S+)$/);if(!m)return;const h=g.closest('h1'),h0=h.offsetHeight;
    g.innerHTML='';g.append(m[1]);const s=document.createElement('span');s.className='nw';s.textContent=m[2];g.append(s);
    if(s.getBoundingClientRect().width>h.clientWidth||h.offsetHeight>h0){g.textContent=t}})}

  function parallax(){
    if(RM)return;const hero=document.querySelector('main .hero');if(!hero)return;
    const fx=hero.querySelector('canvas.fx'),wr=hero.querySelector('.wrap');let raf=0;
    const up=()=>{raf=0;if(!MQ.matches){if(fx)fx.style.transform='';if(wr)wr.style.transform=wr.style.opacity='';return}
      const h=hero.offsetHeight,y=Math.min(scrollY,h);if(fx)fx.style.transform=`translate3d(0,${y*.35}px,0)`;
      if(wr){wr.style.transform=`translate3d(0,${y*.12}px,0)`;wr.style.opacity=String(Math.max(0,1-y/(h*.9)))}};
    addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(up)},{passive:true});up();
  }

  // footer: each link group (a heading and its links) folds open on tap
  function footer(){document.querySelectorAll('footer .foot > div:not(.brand)').forEach(col=>{
    if(col.dataset.fg)return;col.dataset.fg=1;const kids=[...col.children];let g=null,fl=null;
    kids.forEach(k=>{if(k.tagName==='H5'){g=document.createElement('div');g.className='fgrp';fl=document.createElement('div');fl.className='fl';
        k.setAttribute('role','button');k.tabIndex=0;g.append(k,fl);col.appendChild(g);const G=g;
        const t=()=>{const o=G.classList.toggle('open');k.setAttribute('aria-expanded',o)};k.setAttribute('aria-expanded','false');
        k.addEventListener('click',()=>{if(MQ.matches)t()});k.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&MQ.matches){e.preventDefault();t()}})}
      else if(fl)fl.appendChild(k)});
    col.classList.add('fcol')})}

  // glossary: on phones one letter shows at a time; the letter row is a swipeable tab bar
  function glossary(){const sec=document.getElementById('glossary');if(!sec||sec.dataset.gl)return;const az=sec.querySelector('.az');if(!az)return;sec.dataset.gl=1;
    const groups=[];az.querySelectorAll('a[href^="#g-"]').forEach(a=>{const h=document.getElementById(a.getAttribute('href').slice(1));if(!h)return;
      const g=document.createElement('div');g.className='glg';h.before(g);g.appendChild(h);let n=g.nextElementSibling;
      while(n&&!(n.id&&n.id.startsWith('g-'))&&n.classList.contains('gloss')){const x=n.nextElementSibling;g.appendChild(n);n=x}groups.push([a,g])});
    const pick=i=>{groups.forEach(([a,g],j)=>{a.classList.toggle('on',j===i);g.classList.toggle('on',j===i)});
      const a=groups[i][0];az.scrollTo({left:a.offsetLeft-az.offsetLeft-20,behavior:'smooth'})};
    groups.forEach(([a],i)=>a.addEventListener('click',e=>{if(!MQ.matches)return;e.preventDefault();pick(i);
      const y=az.getBoundingClientRect().top+scrollY-80;if(scrollY>y)scrollTo({top:y,behavior:'smooth'})}));
    const sync=()=>sec.classList.toggle('gl-tabs',MQ.matches);sync();MQ.addEventListener&&MQ.addEventListener('change',sync);
    const h=location.hash.match(/^#g-(\w)/);pick(Math.max(0,h?groups.findIndex(([a])=>a.getAttribute('href')==='#g-'+h[1]):0))}

  // timelines: an era bar shows one era at a time (NoC history milestones); long lists show six entries, then "Show all"
  function timelines(){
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
  }

  // headings never end on a lone short word: the last two words of each heading line are kept together
  function widows(){if(!MQ.matches)return;document.querySelectorAll('main :is(h2,h3,h4)').forEach(h=>{
    const w=document.createTreeWalker(h,NodeFilter.SHOW_TEXT);const ts=[];while(w.nextNode())ts.push(w.currentNode);
    ts.forEach(t=>{const n=t.nextSibling;const endsLine=!n||n.nodeName==='BR'||(!t.parentNode.nextSibling&&t.parentNode!==h&&!n);
      if(!(t===ts[ts.length-1]||(n&&n.nodeName==='BR')))return;
      t.textContent=t.textContent.replace(/(\S{1,12}) (\S{1,6})(\s*)$/,'$1\u00a0$2$3')})})}

  ready(()=>{widows();nw();setup();parallax();footer();glossary();timelines()});
})();
