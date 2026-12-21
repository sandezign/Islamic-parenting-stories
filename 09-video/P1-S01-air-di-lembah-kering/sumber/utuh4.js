const op=(e,v)=>id(e).setAttribute('opacity',clamp(v));
const ske=(e,cx,cy,sx,sy,x=0,y=0,r=0)=>id(e).setAttribute('transform',`translate(${x+cx} ${y+cy}) rotate(${r}) scale(${sx} ${sy}) translate(${-cx} ${-cy})`);
/* T(adegan, awal kata, ke-berapa) -> detik lokal kata itu diucapkan */
const T=(a,w,n=0)=>{const k=KATA_.filter(k=>k.a===a&&k.w.toLowerCase().replace(/[^a-z-]/g,'')===w)[n];if(!k)throw Error('kata tidak ada: '+a+' '+w);return k.t0-MULAI[a-1];};
/* benda adegan memudar sebelum larut, supaya nama tokoh tidak terlihat dobel */
const pudar=(t,a,b,daftar)=>{const k=1-seg(t,a,b);daftar.forEach(e=>{const x=id(e);x.setAttribute('opacity',k*(x.hasAttribute('opacity')?+x.getAttribute('opacity'):1));});};
const muncul=(e,t,at,cx,cy,d=.6)=>{const k=seg(t,at-.12,at-.12+d);op(e,k*3);return Math.max(.01,lerp(.72,1,E.back(k)));};
const nama=(e,t,at,cx,cy,b=0,o={})=>{const s=muncul(e,t,at,cx,cy)*(o.s||1)*(1+.012*Math.sin(t*2.2+b));tr(e,o.x||0,(o.y||0)+Math.sin(t*1.7+b)*5,s,0,cx,cy);};
const ombak=(y,t,a=26,f=0)=>{let d=`M-60,2100 L-60,${y}`;for(let x=-60;x<=1140;x+=40)d+=` L${x},${(y+Math.sin(x*.0116+t*1.6+f)*a+Math.sin(x*.023-t*1.1+f)*a*.3).toFixed(1)}`;return d+' L1140,2100 Z';};
const R0=rng(77);
/* tepi air yang tidak rata: tiap arah melebar pada waktunya sendiri, jadi terlihat merembes */
const TEPI=Array.from({length:48},(_,i)=>{const a=i/48*Math.PI*2;return{a,r:1+.09*Math.sin(a*3+1)+.05*Math.sin(a*5+.4),d:.26*(.5+.5*Math.sin(a+2.2))+.07*(.5+.5*Math.sin(a*3))};});
const genangan=(t,m,dur,rx,ry,cx,cy,luar=0)=>{const P=TEPI.map(o=>{const k=E.s(seg(t,m+o.d,m+o.d+dur)),r=k?o.r*k*(1+.012*Math.sin(t*2.2+o.a*3)):0;return[cx+Math.cos(o.a)*(rx*r+luar*Math.min(1,k*3)),cy+Math.sin(o.a)*(ry*r+luar*.5*Math.min(1,k*3))];});
  let d='';P.forEach((q,i)=>{const n=P[(i+1)%P.length],mx=(q[0]+n[0])/2,my=(q[1]+n[1])/2;d+=i?` Q${q[0].toFixed(1)},${q[1].toFixed(1)} ${mx.toFixed(1)},${my.toFixed(1)}`:`M${mx.toFixed(1)},${my.toFixed(1)}`;});const q=P[0],n=P[1];return d+` Q${q[0].toFixed(1)},${q[1].toFixed(1)} ${((q[0]+n[0])/2).toFixed(1)},${((q[1]+n[1])/2).toFixed(1)} Z`;};
/* benda jatuh pelan lalu memantul empuk di pasir */
const jatuh=(e,t,at,cx,cy)=>{const k=seg(t,at-.15,at+.2),u=t-at-.2,s=u>0?.13*Math.exp(-6*u)*Math.cos(15*u):0;op(e,k*4);ske(e,cx,cy,1+s*.8,1-s,0,-130*(1-k*k));};
const gelembung=(wadah,n,x0,x1,y0,y1,r1)=>Array.from({length:n},()=>{const g=svgEl('g',{},id(wadah)),r=10+R0()*r1;svgEl('circle',{r,fill:'#D8F3F8',opacity:.75},g);svgEl('circle',{r:r*.78,fill:AIR,opacity:.35},g);svgEl('ellipse',{cx:-r*.32,cy:-r*.35,rx:r*.22,ry:r*.17,fill:'#fff'},g);return{g,x:lerp(x0,x1,R0()),y0,y1,f:R0(),v:.1+R0()*.09};});
const gerakGel=(G,t)=>G.forEach(o=>{const k=(o.f+t*o.v+10)%1;o.g.setAttribute('transform',`translate(${o.x+Math.sin(t*1.5+o.f*20)*14} ${lerp(o.y0,o.y1,k)})`);o.g.setAttribute('opacity',Math.min(1,k*6,(1-k)*5));});
const G1=gelembung('a1b',12,60,1020,1900,1180,24),G8=gelembung('a8b',9,370,760,1500,1130,18),G9=gelembung('a9b',16,40,1040,1950,790,26),G12=gelembung('a12b',8,60,1020,1920,1560,18);
const RIAK=(w,n)=>Array.from({length:n},()=>svgEl('ellipse',{fill:'none',stroke:AL},id(w)));
const r1=RIAK('a1r',5),r8=RIAK('a8r',3);
const riak=(L,t,cx,cy,rx,ry,tebal,v=.2)=>L.forEach((e,i)=>{const k=(t*v+i/L.length+5)%1;e.setAttribute('cx',cx);e.setAttribute('cy',cy);e.setAttribute('rx',rx*k);e.setAttribute('ry',ry*k);e.setAttribute('stroke-width',tebal*(1-k)+1);e.setAttribute('opacity',Math.min(1,k*5)*(1-k));});
const J5=Array.from({length:9},(_,i)=>svgEl('ellipse',{rx:13-i*.7,ry:8-i*.4,fill:CREAM},id('a5j')));
const jalan5=k=>({x:lerp(310,720,k),y:lerp(1330,1020,k)-40*Math.sin(Math.PI*k)});
const PSR=Array.from({length:14},()=>({e:svgEl('circle',{fill:'#E9C68A'},id('a8d')),x:(R0()-.5)*260,h:60+R0()*110,f:R0(),r:7+R0()*9}));
/* jemaah masa kini: orang kecil, dua arah, langkahnya berayun */
const BAJU=['#FFFFFF','#F4EEE2','#E3DACA','#6E6A63','#FFFFFF','#B9C4BE'],KULIT=['#8C6B4E','#A77B57','#6F4E37'];
const TTS=Array.from({length:12},(_,i)=>({e:svgEl('ellipse',{fill:i%3?AL:AIR},id('a8t')),x:(R0()-.42)*250,h:40+R0()*85,f:R0(),v:.75+R0()*.5,r:5+R0()*7})),KLP=Array.from({length:7},()=>({e:svgEl('path',{fill:'#fff'},id('a8t')),x:230+R0()*600,y:1480+R0()*130,f:R0()*6,r:9+R0()*9}));
const JEM=Array.from({length:74},(_,i)=>{const g=svgEl('g',{},id('a10o'));svgEl('ellipse',{rx:17,ry:4,fill:'#1F2A2C',opacity:.16},g);const b=svgEl('g',{},g);svgEl('path',{d:'M-13,0 Q-17,-40 -8,-47 Q0,-51 8,-47 Q17,-40 13,0 Q0,4 -13,0 Z',fill:BAJU[Math.floor(R0()*BAJU.length)]},b);svgEl('ellipse',{cy:-57,rx:8,ry:9,fill:KULIT[Math.floor(R0()*3)]},b);return{g,b,d:R0(),arah:i%2?1:-1,j:.12+R0()*.8,f:R0()*6,v:.02+R0()*.012,s:.9+R0()*.2};});
const HURUF=['1 2 3','A B C','2 + 3'].map((s,i)=>{const e=svgEl('text',{'text-anchor':'middle','font-size':58,fill:['#FFE2A3','#BFE7E2','#FFC9B0'][i],class:'t'},id('a11s'));e.textContent=s;return{e,x:[375,510,645][i],d:i*.55};});
const DEBU11=Array.from({length:14},()=>({e:svgEl('circle',{r:4+R0()*5,fill:'#FFE9B8'},id('a11d')),x:560+R0()*460,f:R0(),v:.05+R0()*.05}));
const garis=id('a2g'),LG=600;
const judul=(e,t,a,b)=>{const m=E.out(seg(t,a,a+.5)),k=E.in(seg(t,b,b+.35));id(e).style.opacity=m*(1-k);id(e).style.transform=`translateY(${(1-m)*40-k*30}px)`;};

const F={
1(t){const z=lerp(1.5,1.02,E.io(seg(t,0,3.6))),su=E.in(seg(t,6.4,7.6))*950;tr('a1k',nz(t*.4,1)*7,0,z,0,540,1440);
  tr('a1s',0,0,1+.02*Math.sin(t*1.6),0,250,290);tr('a1c1',-t*9+20);tr('a1c2',t*11-40);tr('a1w',0,su);
  id('a1w1').setAttribute('d',ombak(1110,t));id('a1w2').setAttribute('d',ombak(1150,t,24,.8));riak(r1,t,540,1450,460,140,34);gerakGel(G1,t);judul('j1',t,.5,6.5);},
2(t){tr('a2k',nz(t*.4,2)*6,0,1.02+.018*t,0,540,900);tr('a2s',0,0,1+.02*Math.sin(t*1.6),0,820,330);tr('a2c1',t*16-30);tr('a2c2',-t*12+20);
  const k=E.io(seg(t,.2,3.4));garis.setAttribute('stroke-dasharray',`0 ${LG*k} ${LG*(1-k)+.01} 2000`);garis.setAttribute('opacity',k>=1?0:1);},
3(t){const pg=E.s(seg(t,T(3,'meninggalkan'),T(3,'meninggalkan')+1.8)),brg=E.s(seg(t,T(3,'sekantong')-.5,T(3,'sekantong')+1.2));
  tr('a3k',lerp(26,0,E.s(clamp(t/DUR[2]))),-10*brg,lerp(1.02,1.05,E.s(clamp(t/DUR[2])))+.03*brg,0,540,1150);tr('a3s',0,0,1+.02*Math.sin(t*1.6),0,880,270);tr('a3c1',t*9-30);tr('a3c2',-t*8+30);
  /* Nabi Ibrahim datang lebih dulu, Hajar menyusul, Ismail muncul di dekat Hajar */
  const ma=E.out(seg(t,.15,1.5)),mh=E.out(seg(t,T(3,'hajar')-.5,T(3,'hajar')+.6)),mi=seg(t,T(3,'ismail')-.1,T(3,'ismail')+.6);
  op('a3i',ma*3);tr('a3i',-420*(1-ma)-70*pg,Math.sin(t*1.7)*5+10*pg,1-.32*pg,0,265,880);op('a3h',mh*3);tr('a3h',-330*(1-mh),Math.sin(t*1.7+1)*5,1,0,610,890);
  op('a3m',mi*3);tr('a3m',-70*(1-E.out(mi)),Math.sin(t*1.7+1.3)*5,Math.max(.01,lerp(.5,1,E.back(mi))),0,855,965);
  jatuh('a3q',t,T(3,'sekantong'),350,1560);jatuh('a3a',t,T(3,'sewadah'),750,1570);if(t>9.5)pudar(t,10.45,10.65,['a3i','a3h','a3m','a3q','a3a']);},
4(t){const q=[T(4,'apakah'),T(4,'ya'),T(4,'kalau')],ib=E.s(seg(t,T(4,'nabi')-.2,T(4,'nabi')+.7)),hj=E.s(seg(t,T(4,'hajar',1)-.2,T(4,'hajar',1)+.7)),arah=ib-hj;
  tr('a4k',lerp(22,-34,arah),lerp(0,-14,E.s(clamp(t/DUR[3]))),1.03+.05*hj+.02*E.s(clamp(t/DUR[3])),0,lerp(430,620,arah),1100);tr('a4c1',-t*10+40);tr('a4c2',t*11-50);
  /* yang sedang berbicara sedikit lebih besar */
  const bicara=(a,b)=>E.s(seg(t,a-.2,a+.3))*(1-E.s(seg(t,b,b+.5)));
  nama('a4h1',t,.15,255,1100,0,{s:.94+.1*Math.max(bicara(T(4,'hajar'),T(4,'nabi')),bicara(T(4,'hajar',1),99))});nama('a4i',t,T(4,'nabi'),805,1140,1,{s:.94+.1*bicara(T(4,'nabi'),T(4,'hajar',1))});
  [['a4b1',270,950,q[1]-.12],['a4b2',805,985,q[2]-.12],['a4b3',270,950,99]].forEach(([e,x,y,h],i)=>{const s=muncul(e,t,q[i],x,y),z=seg(t,h-.28,h);tr(e,0,-18*z+Math.sin(t*1.5+i)*3,s*(1-.06*z),0,x,y);pudar(t,h-.28,h,[e]);});
  if(t>11)pudar(t,11.95,12.15,['a4h1','a4i','a4b3']);},
5(t){tr('a5k',0,0,1.1-.05*E.s(clamp(t/DUR[4])),0,600,1100);op('a5d',E.s(seg(t,.3,4.6)));
  const k=E.s(seg(t,.5,3.9)),p=jalan5(k);id('a5i').setAttribute('transform',`translate(${p.x} ${p.y+Math.sin(t*1.7)*4}) scale(${lerp(1.12,.85,k)})`);op('a5i',seg(t,0,.45));
  J5.forEach((e,i)=>{const c=i/10,h=jalan5(c);e.setAttribute('cx',h.x);e.setAttribute('cy',h.y+lerp(245,165,c));e.setAttribute('opacity',.8*clamp((k-c-.04)*12));});
  /* bulan dan bintang baru muncul setelah nama berhenti */
  op('a5m',E.s(seg(t,3.5,4.8)));tr('a5m',0,24*(1-E.out(seg(t,3.5,4.8))));for(let i=0;i<6;i++)op('a5t'+i,seg(t,4.1+i*.18,4.7+i*.18)*(.75+.25*Math.sin(t*2.4+i*2)));tr('a5c',t*12-20);judul('j5',t,5.75,7.3);},
6(t){tr('a6k',0,0,1.02+.06*E.s(clamp(t/DUR[5])),0,540,1450);const k=E.io(seg(t,.3,2.2));op('a6g',k);tr('a6c1',t*8);tr('a6c2',-t*7);tr('a6h',0,Math.sin(t*1.7)*4);tr('a6m',0,Math.sin(t*1.7+1)*4);
  const j=seg(k,.45,.8);[['a6q',350,1560],['a6a',750,1570]].forEach(([e,x,y])=>{ske(e+'1',x,y,1+.12*k,1-.68*k);op(e+'1',1-j);ske(e+'0',x,y,1,lerp(1.5,1,k));op(e+'0',j*2);});['a6h','a6m','a6q0','a6a0'].forEach((e,i)=>{if(i<2)op(e,1);});if(t>4)pudar(t,4.5,4.65,['a6h','a6m','a6q0','a6a0']);},
7(t){frame7(t);const k=seg(t,0,.4)*(1-seg(t,14.9,15.15));['med','pS','pM','jalur','angka','debu'].forEach(e=>op(e,k));op('bay',.2*k);if(t>14.5)id('tJudul').style.opacity=k;},
8(t){const g=T(8,'menggali'),m=T(8,'air'),z=T(8,'zamzam');tr('a8k',Math.sin(t*23)*5*seg(t,g,g+.3)*(1-seg(t,m,m+.6)),0,lerp(1.02,1.14,E.io(seg(t,.4,g+.3)))-.12*E.io(seg(t,m+.5,m+3)),0,540,1500);
  op('a8g',1-E.s(seg(t,m,m+1.6)));tr('a8s',0,0,1+.02*Math.sin(t*1.6),0,860,270);tr('a8c',t*9-30);op('a8h',seg(t,.3,.7));op('a8m',seg(t,.3,.7));tr('a8h',0,Math.sin(t*1.7)*4);tr('a8m',0,Math.sin(t*1.7+1)*4);
  PSR.forEach(o=>{const on=seg(t,g,g+.3)*(1-seg(t,m+.3,m+.8)),k=(t*1.3+o.f)%1;o.e.setAttribute('cx',540+o.x*(.35+k));o.e.setAttribute('cy',1500-o.h*4*k*(1-k));o.e.setAttribute('r',o.r);o.e.setAttribute('opacity',on*Math.min(1,(1-k)*3));});
  const cx=530,cy=1540,bs=E.s(seg(t,g+.2,m+.2)),k=E.s(seg(t,m+.35,m+2.5));
  id('a8w').setAttribute('d',genangan(t,g,2.3,480,200,cx,cy,12));op('a8w',.5*bs);
  id('a8k1').setAttribute('d',genangan(t,m-.45,1.9,425,168,cx,cy,10));id('a8k2').setAttribute('d',genangan(t,m-.35,1.9,392,142,cx,cy-4,0));op('a8k1',seg(t,m-.45,m-.2));op('a8k2',seg(t,m-.35,m-.1));
  riak(r8,t,540,1570,lerp(60,390,k),lerp(18,112,k),16,.3);op('a8r',seg(t,m+1,m+1.8));
  [0,1,2].forEach(i=>{const u=E.back(seg(t,m+.95+i*.12,m+2+i*.12));ske('a8u'+i,550,1515,Math.max(.001,u)*(1+.03*Math.sin(t*3.1+i*1.4)),Math.max(.001,u)*(1+.1*Math.sin(t*4.3+i*1.7)),0,10);op('a8u'+i,seg(t,m+.95,m+1.1));});{const m8=seg(t,m+1.6,m+2.2);TTS.forEach(o=>{const q=(t*o.v+o.f)%1;o.e.setAttribute('cx',555+o.x*q);o.e.setAttribute('cy',1448-o.h*4*q*(1-q)+q*70);o.e.setAttribute('rx',o.r*.8);o.e.setAttribute('ry',o.r*1.1);o.e.setAttribute('opacity',m8*Math.min(1,q*8,(1-q)*5));});KLP.forEach(o=>{const s=o.r*Math.max(0,Math.sin(t*2.2+o.f));o.e.setAttribute('d',`M${o.x},${o.y-s} Q${o.x+s*.15},${o.y-s*.15} ${o.x+s},${o.y} Q${o.x+s*.15},${o.y+s*.15} ${o.x},${o.y+s} Q${o.x-s*.15},${o.y+s*.15} ${o.x-s},${o.y} Q${o.x-s*.15},${o.y-s*.15} ${o.x},${o.y-s} Z`);o.e.setAttribute('opacity',m8*.9);});}gerakGel(G8,t);op('a8b',seg(t,m+1.5,m+2.1));tr('a8z',0,0,muncul('a8z',t,z),0,540,700);id('a8zw').setAttribute('d',ombak(lerp(790,600,E.s(seg(t,z+.1,z+1.5))),t*1.6,9));},
9(t){id('a9w1').setAttribute('d',ombak(760,t));id('a9w2').setAttribute('d',ombak(800,t,24,.8));tr('a9c1',t*9-30);tr('a9c2',-t*8+30);tr('a9l',Math.sin(t*.7)*26);gerakGel(G9,t);
  const a=[T(9,'janganlah'),T(9,'di'),T(9,'dan',1)];tr('a9k',0,Math.sin(t*1.3)*6,muncul('a9k',t,T(9,'malaikat')),0,540,1140);
  a.forEach((x,i)=>{const m=E.out(seg(t,x-.15,x+.3)),h=i<2?seg(t,a[i+1]-.4,a[i+1]-.15):0;op('a9p'+i,m*(1-h));tr('a9p'+i,0,(1-m)*26-h*16);});},
10(t){tr('a10k',0,0,1.02+.07*E.s(clamp(t/DUR[9])),0,540,1000);op('a10n',E.out(seg(t,.2,.8)));op('a10s',E.out(seg(t,T(10,'sai'),T(10,'sai')+.5)));
  JEM.map(o=>{const d=((o.d+o.arah*o.v*t)%1+1)%1,e=Math.pow(d,1.5),y=1015+e*640,s=(.42+e*1.5)*o.s,L=60+e*440,x=540+o.arah*o.j*L,l=Math.sin(t*6.2+o.f);o.g.setAttribute('transform',`translate(${x+l*1.2*s} ${y}) scale(${s})`);o.b.setAttribute('transform',`translate(0 ${-Math.abs(l)*2.2}) rotate(${l*2.6})`);o.g.setAttribute('opacity',Math.min(1,d*12,(1-d)*12));return[y,o.g];}).sort((a,b)=>a[0]-b[0]).forEach(p=>id('a10o').appendChild(p[1]));},
11(t){const d=T(11,'berdoa'),k=E.io(seg(t,d-.5,d+.5));const dk=E.io(seg(t,d-.3,12)),am=T(11,'allah'),hg=E.s(seg(t,am-.6,am+1));
  tr('a11k',nz(t*.35,4)*6,-30*dk,1.02+.03*E.s(clamp(t/d))+.25*dk,0,600,1190);op('a11l',(.8+.1*Math.sin(t*2.1))*E.s(seg(t,T(11,'belajar')-.5,T(11,'belajar')+.2))*(1-.5*hg));
  op('a11j',.15+.8*hg+.03*Math.sin(t*1.7)*hg);op('a11jk',hg);DEBU11.forEach(o=>{const q=(o.f+t*o.v)%1;o.e.setAttribute('cx',o.x+Math.sin(t*.9+o.f*20)*26);o.e.setAttribute('cy',1180-q*460);o.e.setAttribute('opacity',hg*.8*Math.min(1,q*5,(1-q)*4));});
  /* lengan bersendi: bahu diam, siku dan tangan berpindah. Turun dulu sedikit sebelum terangkat */
  const n=Math.sin(t*1.8)*3,an=Math.sin(Math.PI*seg(t,d-.85,d-.35))*16,tl=(1-k)*Math.sin(t*9)*5*(Math.sin(t*1.3)>-.4?1:.15);
  [[1,'a11x1','a11h1',452],[-1,'a11x2','a11h2',628]].forEach(([a,x,h,sx])=>{const u=E.back(seg(t,d-.45+(a<0?.08:0),d+.6+(a<0?.08:0))),hx=lerp(sx+a*14+(a<0?tl:0),sx-a*86,u),hy=lerp(1292,1176,u)+an+Math.sin(t*1.8+a)*3*u,ex=lerp(sx-a*78,sx-a*112,u),ey=lerp(1404,1330,u)+an*.5;
    id(x).setAttribute('d',`M${sx},1362 Q${ex},${ey} ${hx},${hy+26}`);id(h).setAttribute('transform',`translate(${hx} ${hy}) rotate(${a*lerp(40,-10,u)+Math.sin(t*1.6)*2*u})`);});
  id('a11pn').setAttribute('transform',`translate(${628-14+tl+34} ${1268+Math.abs(tl)*.6}) rotate(${tl*1.2})`);op('a11pn',1-seg(t,d-1,d-.7));
  ske('a11bd',540,1800,1-.004*Math.sin(t*1.8),1+.007*Math.sin(t*1.8));tr('a11kp',0,n+an*.5+lerp(20,-8,k),1,(1-k)*Math.sin(t*1.5)*3.5+k*Math.sin(t*.9)*1.5,540,1265);
  const b=E.io(seg(t,d-1.1,d-.5));ske('a11b0',760,1255,lerp(1,.5,b),1);op('a11b0',1-seg(b,.5,.9));op('a11b1',seg(b,.5,.9));
  ske('a11p',176,1168,1,1,0,0,Math.sin(t*1.4)*3);
  /* kucing: duduk di ambang jendela, menoleh, lalu melompat ke dekat anak saat 'cemas' */
  const c0=T(11,'cemas'),jg=E.s(seg(t,c0-.35,c0)),lp=seg(t,c0,c0+.62),da=t-c0-.62,mdrt=da>0?.16*Math.exp(-7*da)*Math.cos(17*da):0,le=E.s(lp),mx=lerp(880,815,le),my=lerp(1084,1182,le)-150*4*lp*(1-lp)*.55,gp=lp>0&&lp<1;
  const pj=gp?.12*Math.sin(Math.PI*lp):0,sq=lp<=0?jg*.13:mdrt;id('a11m').setAttribute('transform',`translate(${mx} ${my}) scale(.78)`);
  id('a11mg').setAttribute('transform',`rotate(${gp?-14*Math.sin(Math.PI*lp):0}) scale(${1+sq*.7-pj*.5} ${(1-sq+pj)*(1+.012*Math.sin(t*2.3))})`);op('a11ms',gp?0:.2);
  const manja=E.s(seg(t,c0+1,c0+1.8)),lihat=E.s(seg(t,2.4,3))*(1-E.s(seg(t,4.4,5)));
  tr('a11mk',-9*manja-3*lihat,4*manja+Math.sin(t*2.3)*1.5,1,-13*manja-8*lihat+Math.sin(t*.8)*3,0,-126);
  tr('a11me',0,0,1,Math.sin(t*2.1)*11+Math.sin(t*4.7)*3,44,-22);
  const kd=w=>Math.exp(-Math.pow((((t+w)%2.9)-.35)/.07,2));tr('a11t1',0,0,1,-12*kd(0),-44,-216);tr('a11t2',0,0,1,12*kd(1.3),44,-216);
  const kp=((t+1.1)%3.4)<.14?1:0,tu=Math.max(kp,manja>.5?1:0);op('a11mb',1-tu);op('a11mt',tu);
  const bl=T(11,'belajar');HURUF.forEach(o=>{const a=seg(t,bl-.1+o.d*.5,bl+1.5+o.d*.5);o.e.setAttribute('x',o.x+Math.sin(t*2+o.d*9)*10);o.e.setAttribute('y',1000-130*E.out(a));o.e.setAttribute('opacity',Math.min(1,a*5,(1-a)*4));});},
12(t){tr('a12k',0,0,1.06-.04*E.s(clamp(t/DUR[11])),0,540,1000);tr('a12s',0,0,1+.02*Math.sin(t*1.6),0,860,290);tr('a12c1',t*9-20);tr('a12c2',-t*8+20);id('a12w1').setAttribute('d',ombak(1590,t));id('a12w2').setAttribute('d',ombak(1630,t,24,.8));gerakGel(G12,t);
  tr('a12k2',0,Math.sin(t*1.3)*4,muncul('a12k2',t,.2),0,540,890);[T(12,'aku'),T(12,'aku',1),T(12,'allah')].forEach((x,i)=>{const m=E.out(seg(t,x-.1,x+.35));op('a12t'+i,m);tr('a12t'+i,0,(1-m)*24);});op('a12u',E.out(seg(t,T(12,'allah')+.7,T(12,'allah')+1.2)));}
};
/* perpindahan: larut = lembah yang sama bertukar · air = ombak naik lalu turun · awan = awan lewat */
const PINDAH=['air1','larut','larut','larut','awan','larut','larut','naik','naik','awan','awan'];
const SUBY={1:820,2:640,3:560,4:640,5:640,6:640,7:643,8:470,9:640,10:785,11:385,12:640};
const SNR=[...document.querySelectorAll('.sinar')];
const ANG=Array.from({length:9},()=>({e:svgEl('path',{fill:'none',stroke:'#FFF3D6','stroke-width':6,'stroke-linecap':'round'},id('angin')),y:1120+R0()*620,f:R0(),v:.13+R0()*.08,w:90+R0()*110}));
const di=t=>{let n=12;while(n>1&&t<MULAI[n-1])n--;return n;};
/* subtitle per frasa: potongan ditentukan di sini, supaya tidak tersisa satu kata */
const FRASA={1:[5,2,2,3,2],2:[3,2,2,3],3:[3,2,4,3,4,3,3],5:[4,4,2],6:[3,4],7:[4,5,2,4,3],8:[4,4,4,2],10:[3,3,3],11:[4,2,4,2,4,3,2]};
const KSUB=[];Object.entries(FRASA).forEach(([a,pt])=>{let ks=KATA_.filter(k=>k.a===+a).map(k=>({...k}));if(+a===8){ks=ks.filter(k=>!/^Zamzam/.test(k.w));ks[ks.length-1].t1+=1.5;}
  if(pt.reduce((x,y)=>x+y)!==ks.length)throw Error('frasa adegan '+a+': '+ks.length);let i=0;pt.forEach(n=>{for(let c=0;c<n;c++,i++){if(c<n-1)ks[i].w+='\u2060';else if(ks[i+1])ks[i].t1=Math.min(ks[i].t1,ks[i+1].t0-.36);KSUB.push(ks[i]);}});});
{const lama=subFrame;subFrame=t=>{lama(t);SUB.frasa.forEach(f=>{if(t>=f.a&&t<f.b)f.spans.forEach((s,i)=>{if(t<f.ws[i].t0-.04){s.style.opacity=.32;s.style.transform='none';}});});};}
const WARNA_AWAN={4:['#D99A80','#E5AE92','#BF7F6C'],9:['#DDB98C','#E6C79E','#C99F70'],10:['#E0A56B','#EBB981','#C98C55']};
const SCENE={dur:MULAI[11]+DUR[11],kata:KSUB,audio:{vo:VO_,sfx:[],music:null},
 sub:{gaya:'polos',maks:99,font:"800 64px 'Nunito'",warna:'#1F2A2C',aksen:'#A3431F',kunci:['Hajar','Hajar,','Shafa','Marwah','tujuh','Ibrahim','Ismail','Zamzam','tawakal'],y:t=>({x:W/2,y:SUBY[di(t)]})},
 frame(t){
  for(let n=1;n<=12;n++){const a=MULAI[n-1],b=a+DUR[n-1],pm=PINDAH[n-2],pk=PINDAH[n-1];
    const lari=p=>p==='larut'?.35:p==='air1'?.9:0,mulai=a-lari(pm),habis=b+(pk==='air1'?.35:lari(pk)),on=t>=mulai&&t<habis;
    id('ad'+n).setAttribute('display',on?'inline':'none');if(!on){if(n===7)id('tJudul').style.opacity=0;if(n===1)id('j1').style.opacity=0;if(n===5)id('j5').style.opacity=0;continue;}
    let o=1;if(pm==='larut')o=E.s(seg(t,a-.35,a+.35));if(n===1)o=1-seg(t,MULAI[1],MULAI[1]+.35);id('ad'+n).setAttribute('opacity',o);F[n](t-a);
    if(n===5&&t>=b)id('j5').style.opacity=0;}
  // ombak penutup
  let y=2100;PINDAH.forEach((p,i)=>{if(p!=='naik')return;const b=MULAI[i+1],ke=i===7?760:2100,dari=i===8?760:2100;if(t>b-1&&t<=b)y=lerp(dari,-140,E.io(seg(t,b-1,b-.04)));else{const lm=i===8?1.8:1;if(t>b&&t<b+lm)y=lerp(-140,ke,E.io(seg(t,b+.04,b+lm)));}});
  const ada=y<2099&&!(t>=MULAI[8]+1);id('ombak').setAttribute('display',ada||(t>MULAI[9]-1&&t<MULAI[9]+1.8)?'inline':'none');id('ob1').setAttribute('d',ombak(y,t-MULAI[8]));id('ob2').setAttribute('d',ombak(y+40,t-MULAI[8],24,.8));
  let x=-9999;PINDAH.forEach((p,i)=>{if(p==='awan'){const b=MULAI[i+1];if(Math.abs(t-b)<1.05){x=t<b?lerp(-1500,540,seg(t,b-.75,b)):lerp(540,2580,seg(t,b,b+1.05));['--a','--b','--c'].forEach((n,k)=>id('tirai').style.setProperty(n,WARNA_AWAN[i][k]));}}});id('tirai').setAttribute('display',x<-9000?'none':'inline');id('tirai').setAttribute('transform',`translate(${x} 0)`);
  SNR.forEach((e,i)=>e.setAttribute('transform',`rotate(${t*7+i*9})`));
  {const n=di(t),l=t-MULAI[n-1],a=[2,3,4,6].includes(n)?Math.min(1,l/.6,(DUR[n-1]-l)/.6):0;id('angin').setAttribute('display',a>0?'inline':'none');if(a>0)ANG.forEach(o=>{const q=(t*o.v+o.f)%1,x=-260+q*1500,y=o.y+Math.sin(q*9+o.f*9)*16;o.e.setAttribute('d',`M${x},${y} q${o.w*.3},-18 ${o.w*.6},-2 t${o.w*.7},-8 q26,-22 8,-32 q-18,-4 -18,12`);o.e.setAttribute('opacity',.34*a*Math.min(1,q*6,(1-q)*6));});}
  const n=di(t);$('#mfSub').className=n===5&&t>MULAI[4]+2?'malam':n===11?'hangat':'';
 }};
grainOn(.1);
