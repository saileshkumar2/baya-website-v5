/* r20 (site owner): the 30-second overview film follows the Home story in the same words:
   the problem (data movement, energy, chiplet paths, protocols / time / risk), the brand, The Baya Platform, one unified fabric,
   scale, the AI layer from spec to verified SoC, decades of expertise proven in silicon, and the closing banner.
   Injected into site.js by content.js() after FILMS; uses the engine's helpers (kt, lab, big, glowDot, rr, chip, grad, eases).
   One layout grid for every scene: title centred at TY, visuals between .30H and .88H, captions in mono. */
const FV={TY:.165,TS:48};
const tu=(u,W)=>u*(W<640?1.32:1);
const ttl=(c,W,H,s,t,u,o={})=>kt(c,s,W*.5,H*(o.y||FV.TY),(o.s||FV.TS)*tu(u,W),t-.05,{mw:W*.9});
const mob=c=>c.canvas.clientWidth<640;
const cap=(c,s,x,y,u,a=1,col='#97a7c8',al='center',sz=12)=>{if(s)lab(c,s,x,y,sz*u*(mob(c)?1.55:1),col,al,a)};
function txt(c,s,x,y,size,col,al='center',a=1,w=600){c.save();c.globalAlpha*=a;c.font=`${w} ${size}px ${HF}`;c.textAlign=al;c.fillStyle=col;c.fillText(s,x,y);c.restore()}
function card(c,x,y,w,h,r,u,a=1,stroke='rgba(126,166,255,.28)',fill='rgba(10,22,52,.82)'){c.save();c.globalAlpha*=a;rr(c,x,y,w,h,r);c.fillStyle=fill;c.fill();c.lineWidth=1.2*u;c.strokeStyle=stroke;c.stroke();c.restore()}
function tick(c,x,y,s,u,col='#2ee6b6',a=1){c.save();c.globalAlpha*=a;c.strokeStyle=col;c.lineWidth=Math.max(1.5,s*.16);c.lineCap='round';c.lineJoin='round';c.beginPath();c.moveTo(x-s*.42,y);c.lineTo(x-s*.12,y+s*.3);c.lineTo(x+s*.45,y-s*.34);c.stroke();c.restore()}
function img(c,n,x,y,h,al='left',a=1){const i=getImg(n);if(!(i.complete&&i.naturalWidth))return 0;const w=h*i.naturalWidth/i.naturalHeight;c.save();c.globalAlpha*=a;c.drawImage(i,al==='center'?x-w/2:x,y,w,h);c.restore();return w}

Object.assign(S,{
 /* 1 · the problem, stated as on Home */
 v4gap(c,W,H,t,k,st,u){ttl(c,W,H,'Compute is no longer the limit. | *Data movement is.*',t,u,{y:.15,s:46});
   const x0=W*.1,x1=W*(mob(c)?.7:.76),yb=H*.86,ht=H*.44,p=eio(cl((t-.35)/1.5)),N=90,cp=q=>yb-Math.pow(q,2.5)*ht,mp=q=>yb-q*ht*.1;
   c.strokeStyle='rgba(151,167,200,.18)';c.lineWidth=1;c.beginPath();c.moveTo(x0,yb);c.lineTo(x1,yb);c.stroke();
   if(p>0){c.save();c.fillStyle=`rgba(255,93,122,${.1+.05*Math.sin(t*6)})`;c.beginPath();for(let i=0;i<=N*p;i++){const q=i/N;c.lineTo(lerp(x0,x1,q),cp(q))}for(let i=Math.floor(N*p);i>=0;i--){const q=i/N;c.lineTo(lerp(x0,x1,q),mp(q))}c.fill();c.restore();
     const line=(f,stroke,col)=>{c.save();c.lineWidth=4.5*u;c.lineCap='round';c.strokeStyle=stroke;c.shadowColor=col;c.shadowBlur=16*u;c.beginPath();for(let i=0;i<=N*p;i++){const q=i/N;i?c.lineTo(lerp(x0,x1,q),f(q)):c.moveTo(x0,f(q))}c.stroke();c.restore();glowDot(c,lerp(x0,x1,p),f(p),6*u,'#fff',20*u)};
     line(mp,'#ffc531','#ffc531');line(cp,grad(c,x0,x1,['#2f8cff','#9b7dff','#ff5d7a']),'#ff5d7a')}
   const a=cl((t-1.5)/.35);cap(c,mob(c)?'Compute +60%/yr':'Compute ~60% / year',x1+18*u,cp(1)+5*u,u,a,'#ff9db0','left',13);cap(c,mob(c)?'Memory +7%/yr':'Memory ~7% / year',x1+18*u,mp(1)+5*u,u,a,'#ffd36b','left',13);
   const b=cl((t-1.8)/.35),gx=lerp(x0,x1,.62);if(b>0){c.save();c.globalAlpha=b;c.setLineDash([4*u,5*u]);c.strokeStyle='rgba(255,255,255,.55)';c.lineWidth=1.4*u;c.beginPath();c.moveTo(gx,mp(.62)-6*u);c.lineTo(gx,cp(.62)+6*u);c.stroke();c.restore();
     cap(c,mob(c)?'Gap +50%/yr':'The gap widens ~50% a year',gx+14*u,mp(.62)-(mp(.62)-cp(.62))*.45+4*u,u,b,'#eef3ff','left',13)}},

 v4energy(c,W,H,t,k,st,u){ttl(c,W,H,'Moving data costs *more than computing on it.*',t,u);
   const lx=W*.24,cx=W*.63,cy=H*.6,R=eo(cl((t-.35)/1.3))*H*.25;
   const a0=cl((t-.15)/.3);glowDot(c,lx,cy,5*u,'#2f8cff',16*u);c.globalAlpha=a0;txt(c,'0.1 pJ',lx,cy+46*u,30*tu(u,W)/1.15,'#7cc4ff');c.globalAlpha=1;cap(c,'32-bit add',lx,cy+70*u,u,a0);
   if(R>1){c.save();const g=c.createRadialGradient(cx,cy,0,cx,cy,R);g.addColorStop(0,'rgba(255,93,122,.42)');g.addColorStop(1,'rgba(255,93,122,.05)');c.fillStyle=g;c.beginPath();c.arc(cx,cy,R,0,TAU);c.fill();c.strokeStyle='rgba(255,93,122,.85)';c.lineWidth=2*u;c.shadowColor='#ff5d7a';c.shadowBlur=18*u;c.stroke();c.restore();
     c.save();c.setLineDash([3*u,6*u]);c.strokeStyle='rgba(151,167,200,.35)';c.lineWidth=1.2*u;c.beginPath();c.moveTo(lx+14*u,cy);c.lineTo(cx-R-8*u,cy);c.stroke();c.restore();
     const f=(t*.9)%1;glowDot(c,lerp(lx+14*u,cx-R-8*u,f),cy,3*u,'#ffb3c0',10*u)}
   const n=Math.round(1+6399*eio(cl((t-.45)/1.3)));big(c,n.toLocaleString('en-US')+'×',cx,cy+22*u,84*tu(u,W)/1.2,'#fff','center',cl((t-.35)/.2));
   cap(c,'DRAM read · 640 pJ',cx,cy+54*u,u,cl((t-.7)/.3),'#ffb3c0');if(!mob(c))cap(c,'Energy per 32-bit operation · 45 nm · Horowitz, ISSCC 2014',W*.5,H*.95,u,cl((t-1.2)/.4),'rgba(151,167,200,.75)','center',10.5)},

 v4paths(c,W,H,t,k,st,u){ttl(c,W,H,'Every chiplet *multiplies the paths.*',t,u);
   const n=Math.round(4*Math.pow(8,eio(cl((t-.25)/1.6)))),cx=W*.68,cy=H*.6,R=H*.25,P=[];for(let i=0;i<n;i++){const a=i/n*TAU-Math.PI/2+t*.18;P.push([cx+Math.cos(a)*R,cy+Math.sin(a)*R])}
   c.save();c.globalAlpha=Math.max(.08,Math.min(.6,9/n));c.strokeStyle=grad(c,cx-R,cx+R,['#2f8cff','#2ee6b6']);c.lineWidth=.8*u;c.beginPath();for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){c.moveTo(...P[i]);c.lineTo(...P[j])}c.stroke();c.restore();
   P.forEach(q=>glowDot(c,q[0],q[1],Math.max(2,5.5-n/16)*u,'#e9effc',6));
   big(c,(n*(n-1)/2).toLocaleString('en-US'),W*.3,H*.62,92*tu(u,W)/1.2,'grad','center');cap(c,mob(c)?n+' agents':n+' agents → paths to keep coherent',W*.3,H*.62+34*u,u,1,'#97a7c8','center',13)},

 v4harder(c,W,H,t,k,st,u){ttl(c,W,H,'More protocols. Less time. *Less room for error.*',t,u);
   const X=[W*.2,W*.5,W*.8],ny=H*.7,NS=58*tu(u,W)/1.2,cols=['#2f8cff','#27d3f5','#2ee6b6','#9b7dff','#ffc531','#ff9e5e'];
   /* protocols: 17 releases appear as tiles */
   let a=cl((t-.3)/.3);const pw=W*.032,ph=H*.04,pg=W*.007,pc=6,ox=X[0]-(pc*pw+(pc-1)*pg)/2,oy=H*.34;
   for(let i=0;i<17;i++){const p=bk(cl((t-.35-i*.05)/.25));if(p<=0)continue;const q=i%pc,r=Math.floor(i/pc);c.save();c.translate(ox+q*(pw+pg)+pw/2,oy+r*(ph+pg)+ph/2);c.scale(p,p);rr(c,-pw/2,-ph/2,pw,ph,3*u);c.fillStyle=cols[i%6]+'33';c.fill();c.strokeStyle=cols[i%6];c.lineWidth=1.2*u;c.stroke();c.restore()}
   big(c,String(Math.round(17*eio(cl((t-.35)/1)))),X[0],ny,NS,'grad','center',a);cap(c,'protocol releases',X[0],ny+28*u,u,a);if(!mob(c))cap(c,'in 20 months',X[0],ny+46*u,u,a,'rgba(151,167,200,.7)');
   /* time: concept to tape-out shrinks */
   a=cl((t-.55)/.3);const bw=W*.2,bx=X[1]-bw/2,f=lerp(1,.3,eio(cl((t-.7)/1)));
   if(a>0){c.save();c.globalAlpha=a;rr(c,bx,H*.37,bw,12*u,6*u);c.fillStyle='rgba(255,255,255,.07)';c.fill();rr(c,bx,H*.37,bw*f,12*u,6*u);c.fillStyle='#ffc531';c.shadowColor='#ffc531';c.shadowBlur=12*u;c.fill();c.restore();
     cap(c,'2–3 years',bx,H*.37-10*u,u,a*(1-cl((t-1.2)/.3))*.9+.1,'rgba(151,167,200,.8)','left',10)}
   big(c,f>.6?'2–3 yrs':'9 months',X[1],ny,NS,'#ffc531','center',a);cap(c,mob(c)?'concept to tape-out':'fastest concept to tape-out',X[1],ny+28*u,u,a);if(!mob(c))cap(c,'silicon on a yearly clock',X[1],ny+46*u,u,a,'rgba(151,167,200,.7)');
   /* risk: first-silicon success falls */
   a=cl((t-.8)/.3);const sx=X[2]-W*.09,sw=W*.18,sy=H*.33,sh=H*.17,pts=[[0,33],[.6,24],[.8,14],[1,5]],e=eio(cl((t-.9)/1));
   if(a>0){c.save();c.globalAlpha=a;c.strokeStyle='#ff5d7a';c.lineWidth=3*u;c.shadowColor='#ff5d7a';c.shadowBlur=12*u;c.beginPath();const M=40,f2=q=>q<.6?lerp(33,24,q/.6):q<.8?lerp(24,14,(q-.6)/.2):lerp(14,5,(q-.8)/.2);for(let i=0;i<=M*e;i++){const q=i/M,v=f2(q);const yy=sy+sh*(1-(v-3)/32);i?c.lineTo(sx+q*sw,yy):c.moveTo(sx,yy)}c.stroke();c.restore();
     pts.forEach(([q,v])=>{if(q<=e+.001)glowDot(c,sx+q*sw,sy+sh*(1-(v-3)/32),3.5*u,'#ffb3c0',8*u)})}
   const v=Math.round(e<.6?lerp(33,24,e/.6):e<.8?lerp(24,14,(e-.6)/.2):lerp(14,5,(e-.8)/.2));big(c,v+'%',X[2],ny,NS,'#ff8aa0','center',a);cap(c,'first-silicon success',X[2],ny+28*u,u,a);if(!mob(c))cap(c,'33% in 2016 · 5% in 2026',X[2],ny+46*u,u,a,'rgba(151,167,200,.7)')},

 /* 3 · The Baya Platform: WeaveIP and WeaverPro, in the Home pillar words */
 v4platform(c,W,H,t,k,st,u){ttl(c,W,H,'The Baya *Platform.*',t,u);
   const cw=W*.4,ch=H*.54,y=H*.3,T=tu(u,W)/1.1;[[W*.08,'weaveip.webp',['Best PPA.','Zero risk.'],'System IP · soft or hardened','2× higher performance per silicon area',-1],[W*.52,'weaverpro.webp',['Fastest TTM.','AI speed.'],'System software · AI layer','Spec to verified SoC · minutes per iteration',1]].forEach(([x,logo,hl,s1,s2,d],i)=>{
     const p=eo(cl((t-.25-i*.18)/.55));if(p<=0)return;const xx=x+d*(1-p)*W*.06;c.save();c.globalAlpha=p;
     card(c,xx,y,cw,ch,16*u,u,1,i?'rgba(46,230,182,.45)':'rgba(47,140,255,.5)');const pad=cw*.08;img(c,logo,xx+pad,y+ch*.12,ch*.12,'left');
     big(c,hl[0],xx+pad,y+ch*.5,46*T,'#fff','left');big(c,hl[1],xx+pad,y+ch*.5+52*T,46*T,'grad','left');
     const a2=cl((t-1.1-i*.15)/.35);c.globalAlpha=p*a2;c.fillStyle='rgba(126,166,255,.18)';c.fillRect(xx+pad,y+ch*.78,cw-pad*2,1);c.globalAlpha=p;
     cap(c,s1,xx+pad,y+ch*.86,u,a2,i?'#7ef0cf':'#7cc4ff','left',12.5);if(!mob(c))cap(c,s2,xx+pad,y+ch*.86+21*u,u,a2,'#b4c2de','left',11.5);c.restore()});
   const pl=bk(cl((t-.9)/.35));if(pl>0){c.save();c.translate(W*.5,y+ch*.5);c.scale(pl,pl);glowDot(c,0,0,15*u,'rgba(39,211,245,.35)',18*u);c.strokeStyle='#eaf6ff';c.lineWidth=2.4*u;c.beginPath();c.moveTo(-7*u,0);c.lineTo(7*u,0);c.moveTo(0,-7*u);c.lineTo(0,7*u);c.stroke();c.restore()}},

 /* 5 · scale, in the public numbers */
 v4scale(c,W,H,t,k,st,u){ttl(c,W,H,'From one die to *256 chiplets.*',t,u);
   const e=eio(cl((t-.2)/1.5)),n=Math.max(1,Math.round(Math.pow(256,e))),side=Math.ceil(Math.sqrt(n)),A=H*.56,cx=W*.67,cy=H*.6,s=Math.min(A/Math.max(side,1),A*.3),x0=cx-s*side/2,y0=cy-s*Math.ceil(n/side)/2;
   for(let i=0;i<n;i++){const q=i%side,r=Math.floor(i/side),x=x0+q*s,y=y0+r*s;c.fillStyle=i===n-1?'#ffe08a':'rgba(255,158,94,.8)';rr(c,x+s*.1,y+s*.1,s*.8,s*.8,Math.max(1,s*.12));c.fill();
     if(side<=8){c.fillStyle='rgba(255,197,49,.9)';if(q<side-1&&i+1<n)c.fillRect(x+s*.9,y+s*.45,s*.2,Math.max(1.5,s*.06));if(i+side<n)c.fillRect(x+s*.45,y+s*.9,Math.max(1.5,s*.06),s*.2)}}
   big(c,String(n),W*.27,H*.6,104*tu(u,W)/1.2,'grad','center');cap(c,n>1?'chiplets on one fabric':'die',W*.27,H*.6+32*u,u,1,'#97a7c8','center',13);
   const a=cl((t-1.5)/.35);cap(c,'256 TB/s per chiplet · 2+ GHz',W*.27,H*.6+70*u,u,a,'#ffc9a6','center',12)},

 /* 6 · the AI layer: the three Home steps, spec to SoC */
 v4ai(c,W,H,t,k,st,u){ttl(c,W,H,'AI layer: *from spec to verified SoC.*',t,u);
   const X=[.14,.38,.62,.86].map(v=>W*v),y=H*.5,bw=W*.15,bh=H*.24,pr=cl((t-.35)/1.9),lit=i=>pr>=i/3-.001;
   c.save();c.strokeStyle='rgba(126,166,255,.25)';c.lineWidth=2*u;c.beginPath();c.moveTo(X[0]+bw/2,y);c.lineTo(X[3]-bw/2,y);c.stroke();
   c.strokeStyle=grad(c,X[0],X[3],['#2f8cff','#27d3f5','#2ee6b6']);c.lineWidth=2.6*u;c.shadowColor='#27d3f5';c.shadowBlur=10*u;c.beginPath();c.moveTo(X[0]+bw/2,y);c.lineTo(lerp(X[0]+bw/2,X[3]-bw/2,pr),y);c.stroke();c.restore();
   if(pr>0&&pr<1)glowDot(c,lerp(X[0]+bw/2,X[3]-bw/2,pr),y,4.5*u,'#fff',18*u);
   const names=['Specification','Python','Verified design','SoC integration'];
   X.forEach((x,i)=>{const on=lit(i),p=bk(cl((t-.15-i*.12)/.35));if(p<=0)return;c.save();c.translate(x,y);c.scale(p,p);
     card(c,-bw/2,-bh/2,bw,bh,12*u,u,1,on?(i===3?'#2ee6b6':'#27d3f5'):'rgba(126,166,255,.25)',on?'rgba(12,30,66,.95)':'rgba(10,22,52,.82)');
     const L=-bw/2+bw*.14,R2=bw/2-bw*.14,T0=-bh/2+bh*.2;
     if(i===0){for(let q=0;q<5;q++){c.fillStyle=q?'rgba(151,167,200,.45)':'rgba(234,246,255,.8)';c.fillRect(L,T0+q*bh*.13,(R2-L)*(q?[.9,.7,.85,.55][q-1]:.6),Math.max(2,bh*.045))}}
     if(i===1){const lines=[['def ',.3,'#9b7dff'],['fabric',.6,'#7cc4ff'],['  add',.75,'#2ee6b6'],['  add',.55,'#2ee6b6'],['build()',.5,'#ffc531']];lines.forEach((l,q)=>{const w=(R2-L)*l[1]*cl((t-.5-q*.12)*3);c.fillStyle=l[2];c.globalAlpha=.85;c.fillRect(L+(l[0].startsWith('  ')?bw*.08:0),T0+q*bh*.13,w,Math.max(2,bh*.045))});c.globalAlpha=1}
     if(i===2){const g=3,sp=bw*.2;for(let a2=0;a2<g;a2++)for(let b=0;b<g;b++){const nx=(b-1)*sp,ny=(a2-1)*sp-bh*.02;c.strokeStyle='rgba(47,140,255,.6)';c.lineWidth=1.4*u;if(b<g-1){c.beginPath();c.moveTo(nx,ny);c.lineTo(nx+sp,ny);c.stroke()}if(a2<g-1){c.beginPath();c.moveTo(nx,ny);c.lineTo(nx,ny+sp);c.stroke()}c.fillStyle='#0b1838';c.strokeStyle='#7cc4ff';rr(c,nx-4*u,ny-4*u,8*u,8*u,2*u);c.fill();c.stroke()}
       if(on){const a3=bk(cl((pr-2/3)*6));c.save();c.translate(bw*.3,-bh*.3);c.scale(a3,a3);glowDot(c,0,0,9*u,'#2ee6b6',12*u);tick(c,0,0,10*u,u,'#03231a');c.restore()}}
     if(i===3){const s=bh*.5;chip(c,-s/2,-s/2-bh*.02,s,t,on?1:.55)}
     c.restore();txt(c,names[i],x,y+bh/2+28*u,16*tu(u,W)/1.15,on?'#eef3ff':'rgba(151,167,200,.7)','center',p);if(i&&!mob(c))cap(c,['','via Spec-to-Fabric','in FabricStudio','in SystemStudio'][i],x,y+bh/2+50*u,u,p*(on?1:.5),'#7cc4ff','center',11)});
   const z=bk(cl((t-2.35)/.35));if(z>0){c.save();c.translate(W*.5,H*.9);c.scale(z,z);c.fillStyle='rgba(46,230,182,.12)';c.strokeStyle='#2ee6b6';c.lineWidth=1.2*u;rr(c,-190*u,-17*u,380*u,34*u,17*u);c.fill();c.stroke();cap(c,mob(c)?'✓ Deadlock-free':'✓ Deadlock-free · minutes per iteration',0,4.5*u,u,1,'#bff5e6','center',12);c.restore()}},

 /* 7 · decades of expertise, proven in silicon: the four proofs */
 v4proven(c,W,H,t,k,st,u){ttl(c,W,H,'Deep technology, decades in the making. | *Built by experts. Proven in silicon.*',t,u,{y:.15,s:44});
   const X=[.2,.4,.6,.8].map(v=>W*v),tw=W*.17,th=H*.4,y=H*.33,names=mob(c)?['Tape-outs','Test chips','Emulation','Formal']:['Customer tape-outs','Test chips','Full emulation','Formal verification'];
   X.forEach((x,i)=>{const p=bk(cl((t-.3-i*.16)/.4));if(p<=0)return;c.save();c.translate(x,y+th/2);c.scale(p,p);card(c,-tw/2,-th/2,tw,th,14*u,u,1,'rgba(46,230,182,.4)');
     const iy=-th*.14,s=th*.36;c.lineWidth=1.6*u;
     if(i===0){c.save();c.beginPath();c.arc(0,iy,s*.5,0,TAU);c.fillStyle='rgba(39,211,245,.12)';c.fill();c.strokeStyle='#27d3f5';c.stroke();c.clip();c.strokeStyle='rgba(39,211,245,.5)';c.lineWidth=1*u;for(let q=-3;q<=3;q++){c.beginPath();c.moveTo(q*s*.14,iy-s);c.lineTo(q*s*.14,iy+s);c.stroke();c.beginPath();c.moveTo(-s,iy+q*s*.14);c.lineTo(s,iy+q*s*.14);c.stroke()}c.restore()}
     if(i===1)chip(c,-s*.45,iy-s*.45,s*.9,t);
     if(i===2){for(let q=0;q<3;q++){const yy=iy-s*.42+q*s*.3;rr(c,-s*.5,yy,s,s*.24,3*u);c.fillStyle='rgba(155,125,255,.12)';c.fill();c.strokeStyle='#9b7dff';c.stroke();for(let l=0;l<4;l++){c.fillStyle=Math.sin(t*9+l*1.7+q*2.3)>0?'#2ee6b6':'rgba(46,230,182,.25)';c.fillRect(-s*.38+l*s*.11,yy+s*.09,s*.06,s*.06)}}}
     if(i===3){c.beginPath();c.moveTo(0,iy-s*.52);c.lineTo(s*.42,iy-s*.34);c.lineTo(s*.42,iy+s*.04);c.quadraticCurveTo(s*.4,iy+s*.36,0,iy+s*.54);c.quadraticCurveTo(-s*.4,iy+s*.36,-s*.42,iy+s*.04);c.lineTo(-s*.42,iy-s*.34);c.closePath();c.fillStyle='rgba(46,230,182,.12)';c.fill();c.strokeStyle='#2ee6b6';c.stroke();tick(c,0,iy,s*.4,u)}
     c.restore();txt(c,names[i],x,y+th*.84,15.5*tu(u,W)/1.15*(mob(c)?1.25:1),'#eef3ff','center',p);
     const ck=bk(cl((t-.75-i*.16)/.3));if(ck>0){c.save();c.translate(x+tw/2-14*u,y+14*u);c.scale(ck,ck);glowDot(c,0,0,8*u,'#2ee6b6',10*u);tick(c,0,0,8*u,u,'#03231a');c.restore()}});
   const a=cl((t-1.4)/.4);cap(c,mob(c)?'ISO 9001 · ISO 26262 certified':'ISO 9001 · ISO 26262 certified  ·  Dedicated support from concept to deployment',W*.5,H*.85,u,a,'#7ef0cf','center',13)}
});

FILMS.overview=[{d:2700,v:'v4gap'},{d:2400,v:'v4energy'},{d:2300,v:'v4paths'},{d:2900,v:'v4harder'},{d:2700,v:'reveal'},{d:2800,v:'v4platform'},{d:2600,v:'unify'},{d:2200,v:'v4scale'},{d:3200,v:'v4ai'},{d:2800,v:'v4proven'},{d:3400,v:'slam',o:{words:['Fastest TTM.','Best PPA.','Zero risk.'],logoAt:2,tag:'bayasystems.com'}}];
