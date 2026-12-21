import pathlib;AKAR=str(next(p for p in pathlib.Path(__file__).resolve().parents if p.name=='09-video'))+'/';SP=AKAR+'_bersama/'
src=open(SP+'board3.py').read()
exec(src[:src.index("P={}\n")])
OUT=AKAR+'P1-S01-air-di-lembah-kering/tes-adegan-7/scene.html'
F='saturate(1.55) brightness(1.1) contrast(.94)'
def lembah(extra=''): return f'<image href="assets/gambar/lembah.png" x="-110" y="-120" width="1300" height="2310" preserveAspectRatio="xMidYMid slice" style="filter:{F}" {extra}/>'
g=lambda i,c,x=0,y=0,o='': f'<g id="{i}" {o}><g transform="translate({x} {y})">{c}</g></g>'
halo=el(0,0,110*1.7,110*1.7,'url(#halo)')
M=med('هاجر','Hajar',0,0,110,BR).replace(halo,'')
assert 'url(#halo)' not in M
def papan(t):
    return f'<rect x="-8" y="20" width="16" height="112" fill="#7A4526"/>'+el(0,132,52,9,INK,.25)+f'<rect x="-112" y="-40" width="224" height="80" rx="24" fill="#C17A45"/><rect x="-112" y="22" width="224" height="18" rx="9" fill="#98592E"/><text class="t" x="0" y="16" font-size="50" fill="{CREAM}" text-anchor="middle">{t}</text>'
def angka(n):
    last=n==7
    return el(0,6,54,54,INK,.22)+el(0,0,54,54,AIR if last else CREAM)+el(-17,-25,14,8,'#fff',.85,-30)+f'<text class="t" x="0" y="20" font-size="58" fill="{"#fff" if last else INK}" text-anchor="middle">{n}</text>'
svg=f'''<svg id="s" viewBox="0 0 1080 1920" width="1080" height="1920"><defs><radialGradient id="halo"><stop offset=".5" stop-color="#FFF3CF" stop-opacity=".95"/><stop offset="1" stop-color="#FFF3CF" stop-opacity="0"/></radialGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD3A3"/><stop offset=".45" stop-color="#FFF0D2"/><stop offset="1" stop-color="#FFF6E6"/></linearGradient>
<clipPath id="depan"><polygon points="-110,1800 60,1800 290,1850 400,1990 420,2050 560,2010 760,1880 900,1890 1190,1960 1190,2200 -110,2200"/></clipPath></defs>
<g id="kam"><g id="jauh">{lembah()}<rect x="-200" y="-200" width="1480" height="2500" fill="url(#sky)" style="mix-blend-mode:multiply"/></g>
{g('mat',sun(0,0,82),520,330)}{g('aw1',cloud(0,0,.75),170,420)}{g('aw2',cloud(0,0,.6),870,500)}{g('aw3',cloud(0,0,.4,'#FFFDF6',.8),900,330)}
<g id="tanah">{g('krk',peb(5,9,1640,1760))}<g id="jalur"></g>{g('pS',papan('Shafa'),200,1185)}{g('pM',papan('Marwah'),810,1185)}<g id="debu"></g><ellipse id="bay" rx="84" ry="15" fill="{INK}"/><g id="riak"></g>
<g id="med"><g id="hal">{halo}</g>{M}</g></g>
<g id="pasir"></g>{g('batu',stone(40,1960,460,250,'#6E7770',ROCK)+stone(1060,1960,420,220,'#6E7770',ROCK)+stone(310,1950,220,96,PALE,ROCK))}</g>
<g id="angka">{''.join(g(f'n{n}',angka(n),110+(n-1)*130,1470+(12 if n%2 else -12)) for n in range(1,8))}</g><g id="gel"></g></svg>'''
JS=r'''
/* ===== TES GERAK ADEGAN 7: Hajar, Shafa dan Marwah. Semua posisi dihitung dari t. ===== */
const WAKTU={shafa:[2.2,3.7],perjalanan:[[5.2,6.6],...Array.from({length:6},(_,i)=>[7.1+i*1.04,7.1+i*1.04+.84])],judul:8.9};
const S={x:205,y:905},M={x:805,y:880},AWAL={x:505,y:1060},DALAM=250;
const id=i=>document.getElementById(i),tr=(e,x=0,y=0,s=1,r=0,cx=0,cy=0)=>e.setAttribute('transform',`translate(${x} ${y}) translate(${cx} ${cy}) rotate(${r}) scale(${s}) translate(${-cx} ${-cy})`);
const lengkung=k=>({x:lerp(S.x,M.x,k),y:lerp(S.y,M.y,k)+DALAM*Math.pow(Math.sin(Math.PI*k),2)});
function posisi(t){
  const [a,b]=WAKTU.shafa; if(t<a)return AWAL;
  if(t<b){const k=E.s(seg(t,a,b));return{x:lerp(AWAL.x,S.x,k),y:lerp(AWAL.y,S.y,k)+60*Math.sin(Math.PI*k)};}
  let p=S; WAKTU.perjalanan.forEach(([u,v],i)=>{if(t>=u){const k=E.s(seg(t,u,v));p=lengkung(i%2?1-k:k);}}); return p;
}
const rata=t=>{let x=0,y=0,n=0;for(let d=-.6;d<=.61;d+=.1){const p=posisi(t+d);x+=p.x;y+=p.y;n++;}return{x:x/n,y:y/n};};
const JL=Array.from({length:19},(_,i)=>{const p=lengkung(i/18);return{k:i/18,e:svgEl('ellipse',{cx:p.x,cy:p.y+178,rx:8,ry:6,fill:'#FFF8E8'},id('jalur'))};});
const DB=Array.from({length:8},()=>svgEl('circle',{fill:'#FFE9C2'},id('debu')));
const RK=svgEl('circle',{r:100,fill:'none',stroke:'#FFF8E8'},id('riak'));
const R=rng(11),PS=Array.from({length:16},()=>({e:svgEl('ellipse',{ry:3,fill:'#FFF0CF'},id('pasir')),x:R()*1300,y:1240+R()*500,v:26+R()*46,w:14+R()*26,f:R()*6}));
const GL=Array.from({length:9},(_,i)=>({e:svgEl('circle',{fill:'#D8F3F8'},id('gel')),x:830+R()*120,d:i*.11,v:90+R()*90,r:6+R()*11}));
const TIBA=WAKTU.perjalanan.map(p=>p[1]);
const tiba=(t,b)=>t<b?0:Math.exp(-3.4*(t-b))*Math.sin(15*(t-b));
const JD=$('#tJudul');
const SCENE={dur:15,
 kata:[['Hajar',.35,.75],['tidak',.75,1.05],['hanya',1.05,1.4],['menunggu.',1.4,2.0],['Ia',2.35,2.55],['naik',2.55,2.85],['ke',2.85,3.0],['bukit',3.0,3.35],['Shafa,',3.35,3.85],['mencari',4.05,4.45],['orang.',4.45,4.95],['Lalu',5.25,5.5],['ke',5.5,5.65],['bukit',5.65,6.0],['Marwah.',6.0,6.6],['Bolak-balik,',7.05,7.75],['tujuh',7.85,8.15],['kali.',8.15,8.6]].map(([w,t0,t1])=>({w,t0,t1})),
 sub:{gaya:'polos',font:"800 64px 'Nunito'",warna:'#1F2A2C',aksen:'#A3431F',kunci:['Hajar','Shafa','Marwah','tujuh'],y:.335},
 build(tl){wIn(tl,JD,WAKTU.judul,{st:.08});},
 frame(t){
  const p=posisi(t),q=rata(t),z=lerp(1.3,1.03,E.io(seg(t,1.6,4.0)))+.05*E.s(seg(t,12.2,15));
  const kx=-(q.x-505)*.16+nz(t*.35,1)*6,ky=lerp(-60,0,E.io(seg(t,1.6,4)))+nz(t*.35,2)*5;
  tr(id('kam'),kx*.35,ky,z,0,540,1100);
  tr(id('jauh'),kx*.1,0);tr(id('tanah'),kx*.35,0);tr(id('batu'),kx*1.1,0,1);
  tr(id('mat'),0,nz(t*.4,5)*4,1+.02*Math.sin(t*1.6),0,520,330);
  tr(id('aw1'),t*9-40,0);tr(id('aw2'),-t*7+40,0);tr(id('aw3'),t*13-70,0);
  // lingkaran nama: melayang dan bergeser halus, tanpa pantulan atau gerak tubuh
  const my=Math.sin(t*1.9)*5,jalan=Math.hypot(posisi(t+.04).x-posisi(t-.04).x,posisi(t+.04).y-posisi(t-.04).y)/.08;
  tr(id('med'),p.x,p.y+my);tr(id('hal'),0,0,1+.05*Math.sin(t*2.4)+.16*E.out(seg(t,.2,.8))*(1-seg(t,.8,1.6)));
  const b=id('bay');b.setAttribute('cx',p.x);b.setAttribute('cy',p.y+188);b.setAttribute('opacity',.2);
  DB.forEach((e,i)=>{const h=posisi(t-.05*(i+1));e.setAttribute('cx',h.x);e.setAttribute('cy',h.y+176-i*2);e.setAttribute('r',Math.max(1,15-i*1.5));e.setAttribute('opacity',clamp(jalan/700)*.6*(1-i/8));});
  const [u,v]=WAKTU.perjalanan[0],maju=E.s(seg(t,u,v));
  JL.forEach(o=>{const on=t>=u?clamp((maju-o.k)*12+.2):0;o.e.setAttribute('opacity',.9*on);});
  // riak lembut saat sampai, dan saat mencari dari Shafa
  let r=-1;[WAKTU.shafa[1],WAKTU.shafa[1]+.65,...TIBA].forEach(x=>{if(t>=x&&t<x+.8)r=(t-x)/.8;});
  RK.setAttribute('cx',p.x);RK.setAttribute('cy',p.y+my);RK.setAttribute('r',112+90*E.out(Math.max(0,r)));RK.setAttribute('stroke-width',r<0?0:10*(1-r));RK.setAttribute('opacity',r<0?0:.8*(1-r));
  let gs=tiba(t,WAKTU.shafa[1]),gm=0;TIBA.forEach((x,i)=>{if(t>=x){if(i%2)gs=tiba(t,x);else gm=tiba(t,x);}});
  tr(id('pS'),0,0,1,gs*5,200,1317);tr(id('pM'),0,0,1,gm*5,810,1317);
  TIBA.forEach((x,i)=>{const e=id('n'+(i+1)),k=seg(t,x-.06,x+.34),cx=110+i*130,cy=1470+(i%2?-12:12);e.setAttribute('opacity',clamp(k*4));
    tr(e,0,(1-E.out(k))*50+(t>x+.4?Math.sin(t*2.2+i*.8)*4:0),Math.max(.01,E.back(k)),0,cx,cy);});
  const t7=TIBA[6];GL.forEach(o=>{const a=t-t7-.15-o.d,k=clamp(a/1.7);o.e.setAttribute('cx',o.x+Math.sin(a*4+o.d*20)*10);o.e.setAttribute('cy',1430-o.v*Math.max(0,a));o.e.setAttribute('r',o.r);o.e.setAttribute('opacity',a<0?0:.85*(1-k));});
  PS.forEach(o=>{const x=((o.x+t*o.v)%1300)-110;o.e.setAttribute('cx',x);o.e.setAttribute('cy',o.y+Math.sin(t*1.2+o.f)*8);o.e.setAttribute('rx',o.w);o.e.setAttribute('opacity',.35+.2*Math.sin(t+o.f));});
 }};
grainOn(.1);
'''
open(OUT,'w').write(f'''<!--@TITLE Tes gerak adegan 7: Shafa dan Marwah-->
<!--@RASIO 9:16-->
<!--@HEAD-->
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Baloo+2:wght@800&family=Nunito:wght@800&display=block">
<style>
#stage{{background:#F3C88C}}#s{{position:absolute;inset:0}}.t,.judul{{font-family:'Baloo 2';font-weight:800}}.s{{font-family:Nunito;font-weight:800}}
#mfSub{{text-shadow:0 0 10px #FFF1D4,0 0 22px #FFF1D4!important}}
.judul{{position:absolute;left:70px;width:860px;top:585px;text-align:center;font-size:84px;line-height:1.1;color:{INK};opacity:0;text-shadow:0 0 22px #FFF1D4}}
</style>
<!--@BODY-->
{svg}
<div class="judul" id="tJudul">Hitung bersama!</div>
<!--@SCRIPT-->
{JS}''')
