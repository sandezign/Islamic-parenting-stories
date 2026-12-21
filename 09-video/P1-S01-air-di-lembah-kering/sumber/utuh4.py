import pathlib;AKAR=str(next(p for p in pathlib.Path(__file__).resolve().parents if p.name=='09-video'))+'/';SP=AKAR+'_bersama/'
import re,json
src=open(SP+'board3.py').read();exec(src[:src.index("P={}\n")])
src=open(SP+'board3.py').read()
t7=open(AKAR+'P1-S01-air-di-lembah-kering/sumber/tes7.py').read()
D=AKAR+'P1-S01-air-di-lembah-kering/'
exec(open(SP+'hewan.py').read())
def sun(x,y,r=85):
    s=''.join(f'<rect x="{-r*.055}" y="{-r*1.62}" width="{r*.11}" height="{r*(.24 if k%2 else .36)}" rx="{r*.055}" fill="#FFD980" transform="rotate({k*30})"/>' for k in range(12))
    return f'<g transform="translate({x} {y})"><g class="sinar">{s}</g></g>'+el(x,y,r*1.22,r*1.22,'#FFE2A0',.55)+el(x,y,r,r,'#FFC95C')+el(x-r*.25,y-r*.25,r*.45,r*.4,'#FFDD8E')
g=lambda i,c,x=0,y=0,o='':f'<g id="{i}" {o}><g transform="translate({x} {y})">{c}</g></g>'
LM='assets/gambar/Misty%20Stone%20Valley%20at%20Dawn.png'
def lem(s,x,y,f='saturate(1.55) brightness(1.1) contrast(.94)',tint='url(#sky)',i=''):
    return f'<g {i}><image href="{LM}" x="{x-80}" y="{y-60}" width="{1080*s+160}" height="{1920*s+284}" preserveAspectRatio="xMidYMid slice" style="filter:{f}"/><rect x="-300" y="-300" width="1700" height="2600" fill="{tint}" style="mix-blend-mode:multiply"/></g>'
CX=lambda s:f'<g transform="translate(540 960)">{s}</g>'
A_={}
A_[1]=g('a1k',lem(1.15,-80,-420)+g('a1s',sun(0,0),250,290)+g('a1c1',cloud(0,0,.8),760,290)+g('a1c2',cloud(0,0,.5),900,640)
 +g('a1w',f'<path id="a1w1" fill="{AD}"/><path id="a1w2" fill="{AIR}"/>'+bintik(1230,1860,14,3)+'<g id="a1r"></g><g id="a1b"></g>'+tepi))
A_[2]=g('a2k',lem(1,0,0)+g('a2s',sun(0,0,100),820,330)+g('a2c1',cloud(0,0),250,330)+g('a2c2',cloud(0,0,.55),640,800)+peb(5,11,1330,1780)+f'<path id="a2g" d="M545,2060 C600,1850 470,1760 500,1660 S 480,1600 522,1545" fill="none" stroke="{AIR}" stroke-width="30" stroke-linecap="round"/>')
A_[3]=g('a3k',lem(1.15,-80,-160)+g('a3s',sun(0,0,80),880,270)+g('a3c1',cloud(0,0,.9),250,310)+g('a3c2',cloud(0,0,.5),640,430)+g('a3i',IB(0,0,140),265,880)+g('a3h',HJ(0,0,140),610,890)+g('a3m',IS(0,0,95),855,965)+peb(9,7,1660,1840)+g('a3q',kantong(0,0,1.0),350,1560)+g('a3a',wadah(0,0,1.0),750,1570))
A_[4]=g('a4k',lem(1.6,-300,-60)+g('a4c1',cloud(0,0,.7),820,270)+g('a4c2',cloud(0,0,.5),220,360)+g('a4h1',HJ(0,0,140),255,1100)+g('a4i',IB(0,0,140),805,1140)
 +g('a4b1',balon(0,0,740,['“Apakah Allah yang','memerintahkanmu','melakukan ini?”'],(190,170),58),80,615)+g('a4b2',balon(0,0,260,['“Ya.”'],(110,130),66),675,790)+g('a4b3',balon(0,0,820,['“Kalau begitu, Allah tidak','akan menelantarkan kami.”'],(190,170),58),80,690))
A_[5]=g('a5k',lem(1.1,-50,-40)+'<rect id="a5d" x="-300" y="-300" width="1700" height="2600" fill="url(#dusk)" style="mix-blend-mode:multiply"/>'+g('a5m',path('M760,230 A105,105 0 1 0 860,395 A86,86 0 1 1 760,230 Z','#FFE7A8'))
 +''.join(g(f'a5t{i}',star(0,0,r),x,y) for i,(x,y,r) in enumerate([(180,260,26),(360,390,16),(560,250,20),(940,540,16),(140,560,14),(450,190,12)]))+g('a5c',cloud(0,0,.6,'#FFE3CC',.85),200,860)+'<g id="a5j"></g>'+g('a5i',IB(0,0,125)))
gry='saturate(.5) brightness(1.02)'
A_[6]=g('a6k',lem(1.15,-80,-160)+lem(1.15,-80,-160,gry,'#EFE3D2','id="a6g"')+g('a6c1',cloud(0,0,.8,'#FBF5EA',.9),250,330)+g('a6c2',cloud(0,0,.6,'#FBF5EA',.9),790,430)+g('a6h',HJ(0,0,145),400,900)+g('a6m',IS(0,0,100),740,960)+peb(9,7,1660,1840)
 +g('a6q0',kantong(0,0,1.0,0),350,1560)+g('a6q1',kantong(0,0,1.0),350,1560)+g('a6a0',wadah(0,0,1.0,0),750,1570)+g('a6a1',wadah(0,0,1.0),750,1570))
# adegan 7 dari tes yang sudah disetujui
exec(t7[t7.index("F='saturate"):t7.index("svg=f'''")],globals());lembah7=lembah().replace('assets/gambar/lembah.png',LM)
s7=t7[t7.index('<g id="kam">'):t7.index("</svg>'''")];s7=eval("f'''"+s7+"'''").replace('assets/gambar/lembah.png',LM)
A_[7]=s7

exec(src[src.index("kolam="):src.index("P[8]=")],globals())
mun=re.findall(r'<path[^>]*/>',muncrat);assert len(mun)==3
A_[8]=g('a8k',lem(1.15,-80,-160)+lem(1.15,-80,-160,gry,'#EFE3D2','id="a8g"')+g('a8s',sun(0,0,85),860,270)+g('a8c',cloud(0,0,.9),240,310)+g('a8h',HJ(0,0,140),250,900)+g('a8m',IS(0,0,100),810,950)+'<path id="a8w" fill="#8F5E2C"/><g id="a8d"></g><g id="a8p">'
 +f'<path id="a8k1" fill="{AD}"/><path id="a8k2" fill="{AIR}"/>'+'<g id="a8r"></g>'+''.join(f'<g id="a8u{i}">{m}</g>' for i,m in enumerate(mun))+'</g><g id="a8t"></g><g id="a8b"></g>'+peb(12,6,1790,1870)+f'<g id="a8z"><text class="t" x="540" y="745" font-size="150" fill="#FFF8E8" text-anchor="middle" stroke="{AD}" stroke-width="12" stroke-linejoin="round" paint-order="stroke">Zamzam</text><g clip-path="url(#hurufz)"><path id="a8zw" fill="{AIR}"/></g></g>')
def kartu(i,ls,y0): return f'<g id="{i}">'+''.join(f'<text class="s" x="540" y="{y0+k*74}" font-size="{z}" fill="{c}" text-anchor="middle">{l}</text>' for k,(z,c,l) in enumerate(ls))+'</g>'
A_[9]=f'<rect x="-100" y="-100" width="1280" height="2100" fill="#A9DFE8"/>'+g('a9c1',cloud(0,0,.8),230,260)+g('a9c2',cloud(0,0,.6),850,360)+f'<path id="a9w1" fill="{AD}"/><path id="a9w2" fill="{AIR}"/>'+g('a9l',bintik(870,1860,18,8))+'<g id="a9b"></g>'+tepi+g('a9k',f'<rect x="100" y="920" width="880" height="440" rx="64" fill="{CREAM}"/><text class="s" x="540" y="1012" font-size="46" fill="{AD}" text-anchor="middle">Malaikat itu berkata</text>'
 +kartu('a9p0',[(58,INK,'“Janganlah kalian takut'),(58,INK,'ditelantarkan.')],1135)+kartu('a9p1',[(58,INK,'Di sini ada Rumah Allah'),(58,INK,'yang akan dibangun oleh'),(58,INK,'anak ini dan ayahnya,')],1110)+kartu('a9p2',[(58,INK,'dan Allah tidak'),(58,INK,'menelantarkan ahli-Nya.”'),(46,AD,'ahli-Nya = orang-orang-Nya')],1110))
# adegan 10 dan 11: gaya storyboard sebelumnya
cols=''
for i,s_ in enumerate([.3,.44,.66,1]):
    for sd in (-1,1):
        x=540+sd*520*s_;cols+=poly(f'{x-34*s_},{1000-520*s_} {x+34*s_},{1000-520*s_} {x+34*s_},{1000+460*s_} {x-34*s_},{1000+460*s_}',['#E6DDC8','#E0D6C3','#D8CDB8','#CFC3AD'][i])
A_[10]=g('a10k','<rect x="-300" y="-300" width="1700" height="2600" fill="#EFE7D6"/>'+poly('-300,-480 1380,-480 700,860 380,860','#DDD1BB')+poly('-400,2300 1480,2300 690,1000 390,1000','#D9CDB6')+poly('200,2300 880,2300 600,1000 480,1000','#E9E0CE')+cols+'<g id="a10o"></g>')+g('a10n',med('محمد ﷺ','Nabi Muhammad ﷺ',0,0,130,TEAL),540,400)+g('a10s',f'<text class="s" x="540" y="905" font-size="46" fill="{INK}" text-anchor="middle" stroke="#EFE7D6" stroke-width="12" stroke-linejoin="round" paint-order="stroke">Sa’i: berjalan antara Shafa dan Marwah</text>')
b2=open(SP+'board2.py').read();q=b2[b2.index("P[11]=("):b2.index("P[12]=")];P={};exec(q,globals());K=P[11]
K=K[:K.index('<text')]
lengan=[path('M410,1400 Q330,1330 350,1200 L392,1196 Q395,1290 470,1330 Z','#2F6F73'),path('M670,1400 Q750,1330 730,1200 L688,1196 Q685,1290 610,1330 Z','#235457')]
tangan=[el(370,1180,27,34,'#B98058',1,-14),el(710,1180,27,34,'#B98058',1,14)]
badan=K[K.index('<path d="M400,1800'):K.index(lengan[0])];kep=K[K.index(tangan[1])+len(tangan[1]):]
for z in lengan+tangan: assert K.count(z)==1; K=K.replace(z,'')
K=K.replace(badan,'').replace(kep,'')
buku=poly('620,1245 760,1225 770,1255 630,1262','#FFF6E5')+poly('760,1225 900,1245 890,1262 770,1255','#F0E2C8');assert K.count(buku)==1;K=K.replace(buku,'')
exec(src[src.index("kucing=el("):src.index("SIL=")],globals())
ekor=path('M55,-6 Q130,-20 118,-84 Q112,-104 98,-92 Q104,-40 50,-34 Z','#43302A');assert kucing.count(ekor)==1
tunas=g('a11p',path('M270,1150 Q215,1110 226,1050 Q275,1075 271,1150 Z','#3F8F5E')+path('M271,1150 Q270,1060 322,1030 Q340,1095 272,1150 Z','#56A972'),-95,18)+g('a11v',path('M236,1242 L226,1150 H316 L306,1242 Z','#E77F5B'),-95,18)
for a_,b_ in [("230,1258 260,1030 285,1030 270,1258","#8A5230"),("180,1040 225,940 335,940 380,1040","#F0B548")]:
    m=re.search(re.escape(a_)+r'" fill="([^"]+)"',K);assert m,a_;K=K.replace(m[0],a_+f'" fill="{b_}"')
hias=''.join(el(60+x*120+(y%2)*60,120+y*118,7,7,'#D98E55',.8) for y in range(10) for x in range(9))
hias+='<rect x="90" y="770" width="430" height="24" rx="10" fill="#7A4528"/><rect x="130" y="794" width="18" height="34" fill="#5A3222"/><rect x="462" y="794" width="18" height="34" fill="#5A3222"/>'
hias+=''.join(f'<rect x="{x}" y="{770-h}" width="{w}" height="{h}" rx="6" fill="{c}"/><rect x="{x}" y="{770-h+16}" width="{w}" height="8" fill="#FFF3D6" opacity=".7"/>' for x,w,h,c in [(110,32,116,'#2F9C95'),(146,26,96,'#E77F5B'),(176,36,124,'#3F6590'),(216,28,104,'#E9B44C')])
hias+=el(330,706,50,50,'#7CC4CF')+path('M300,690 Q320,664 350,676 Q346,700 322,704 Q306,708 300,690 Z M334,720 Q360,708 372,722 Q358,748 340,746 Z','#6BAA6E')+grs('M330,756 v10 M300,768 h60','#8A5230',9)
hias+=el(442,748,30,22,'#F6C9A0')+el(442,716,22,21,'#F6C9A0')+el(426,698,9,9,'#F6C9A0')+el(458,698,9,9,'#F6C9A0')+el(442,722,10,8,'#FFF3DC')+el(435,713,2.6,3,'#3A261C')+el(449,713,2.6,3,'#3A261C')+el(442,719,3,2.4,'#3A261C')
hias+='<rect x="684" y="1080" width="292" height="26" rx="10" fill="#7A4528"/>'
# hias diletakkan tepat setelah dinding
pot=[m.end() for m in re.finditer(r'/>',K)];K=K[:pot[2]]+hias+K[pot[2]:]
karpet=el(540,1800,470,96,'#E9B44C')+el(540,1800,410,78,'#B5533A')+el(540,1800,330,58,'#F3D6A2')+''.join(el(540+math.cos(a)*370,1800+math.sin(a)*67,10,7,'#FFF3D6') for a in [i*math.tau/18 for i in range(18)])
badan2=path('M400,1800 Q385,1370 455,1290 Q540,1245 625,1290 Q695,1370 680,1800 Q540,1826 400,1800 Z','#2F7F84')+path('M590,1275 Q695,1340 680,1800 Q642,1810 600,1813 Q640,1450 590,1275 Z','#235F66')+grs('M396,1600 Q540,1628 684,1600',KR,20,.85)+grs('M394,1642 Q540,1670 685,1642','#F0B548',9,.9)+grs('M540,1290 Q530,1440 538,1590','#256A70',6)
kep2=path('M508,1250 H572 V1292 Q540,1308 508,1292 Z','#A97148')+grs('M484,1284 Q540,1312 596,1284',KR,13)+f'<g transform="translate(540 1650)">'+el(-100,-492,20,27,'#C98F62')+el(100,-492,20,27,'#A97148')+el(0,-500,98,106,'#C98F62')+path('M-104,-484 Q-122,-626 -10,-634 Q-2,-654 20,-648 Q12,-640 14,-634 Q122,-624 104,-484 Q88,-402 56,-412 Q44,-394 22,-406 Q0,-392 -20,-406 Q-44,-394 -56,-412 Q-88,-402 -104,-484 Z','#3A261C')+rambut_kilau(-500)+'</g>'
pensil='<g transform="rotate(24)"><rect x="-8" y="-96" width="16" height="86" rx="4" fill="#F0B548"/><rect x="-8" y="-104" width="16" height="16" rx="5" fill="#E8746C"/></g>'
meong=g('a11me',KC_EKOR)+KC_BADAN+KC_KALUNG+'<g id="a11mk">'+g('a11t1',kc_telinga(-1))+g('a11t2',kc_telinga(1))+KC_KEPALA+f'<g id="a11mb">{KC_BUKA}</g><g id="a11mt">{KC_TUTUP}</g></g>'
A_[11]=g('a11k',K+karpet+'<ellipse id="a11l" cx="285" cy="1130" rx="330" ry="290" fill="url(#hangat)" style="mix-blend-mode:soft-light"/><ellipse id="a11j" cx="830" cy="920" rx="560" ry="520" fill="url(#hangat)" style="mix-blend-mode:soft-light"/><rect id="a11jk" x="718" y="778" width="224" height="284" fill="#FFF3CF"/><rect x="822" y="778" width="16" height="284" fill="#5A3222"/><g id="a11d"></g>'+tunas+g('a11b0',buku)+g('a11b1','<rect x="728" y="1232" width="170" height="28" rx="7" fill="#3F6590"/><rect x="738" y="1206" width="150" height="27" rx="7" fill="#FFF6E5"/><rect x="732" y="1180" width="160" height="27" rx="7" fill="#E77F5B"/>')
 +'<path id="a11x1" fill="none" stroke="#2F7F84" stroke-width="64" stroke-linecap="round"/><path id="a11x2" fill="none" stroke="#235F66" stroke-width="64" stroke-linecap="round"/><g id="a11pn">'+pensil+'</g>'+g('a11h1',tangan2(0,0,0,'#C98F62','#A97148',-1))+g('a11h2',tangan2(0,0,0,'#C98F62','#A97148'))
 +g('a11bd',badan2)+g('a11kp',kep2)+f'<g id="a11m"><ellipse id="a11ms" cx="8" cy="5" rx="100" ry="11" fill="{INK}" opacity=".2"/><g id="a11mg">{meong}</g></g><g id="a11s"></g>')
A_[12]=g('a12k',lem(1.25,-120,-60)+g('a12s',sun(0,0,80),860,290)+g('a12c1',cloud(0,0,.8),230,330)+g('a12c2',cloud(0,0,.5),820,500)+f'<path id="a12w1" fill="{AD}"/><path id="a12w2" fill="{AIR}"/>'+bintik(1700,1880,6,5)+'<g id="a12b"></g>')+g('a12k2',f'<rect x="110" y="640" width="860" height="500" rx="64" fill="{CREAM}" opacity=".95"/>'
 +''.join(f'<g id="a12t{i}"><text class="t" x="540" y="{760+i*80}" font-size="{z}" fill="{c}" text-anchor="middle">{l}</text></g>' for i,(z,c,l) in enumerate([(68,INK,'Aku berusaha,'),(68,INK,'aku berdoa,'),(58,AD,'Allah tidak meninggalkanku.')]))
 +f'<g id="a12u"><text class="s" x="540" y="1012" font-size="42" fill="#56605E" text-anchor="middle">HR. Bukhari 3364 · QS. Ibrahim: 37</text><text class="t" x="540" y="1090" font-size="50" fill="{BR}" text-anchor="middle">Satu Kisah, Satu Kebaikan</text></g>')
# ----- waktu kata perkiraan, diganti waktu suara asli nanti -----
DUR=[7.5,6,11,12.5,8,5,15.5,11,13.5,7,13,7]
MUL=[sum(DUR[:i]) for i in range(12)]
vo={}
for l in open(D+'naskah.md'):
    c=[x.strip() for x in l.split('|')]
    if len(c)>6 and c[1].isdigit(): vo[int(c[1])]=re.sub(r'\[.*?\]\s*','',c[5])
assert len(vo)==12
KATA=[dict(a=n,w=w,t0=round(MUL[n-1]+.35+x,2),t1=round(MUL[n-1]+.35+y,2)) for n in range(1,13) for w,x,y in json.load(open(D+'assets/audio/waktu-kata.json'))[str(n)]]
polos=lambda s:re.sub(r"[^a-z]","",s.lower())
for n in range(1,13):   # naskah dan suara harus sama persis
    assert polos(' '.join(k['w'] for k in KATA if k['a']==n))==polos(vo[n]),(n,vo[n])
VO=[dict(src=f'assets/audio/vo-{n:02d}.mp3',at=MUL[n-1]+.35,teks=vo[n].replace('"','')) for n in range(1,13)]
awan_tirai=f'<g id="tirai"><rect x="-820" y="-100" width="1640" height="2120" fill="#FFF6E4"/>'+''.join(cloud(sd*(800+(i%2)*60),60+i*230,2.1,'#FFF6E4',1) for sd in(-1,1) for i in range(9))+''.join(cloud(x,y,z,'#FFFEFA',1) for x,y,z in [(-420,300,1.6),(260,180,1.2),(-60,700,1.9),(480,960,1.5),(-500,1180,1.4),(120,1420,1.8),(-300,1760,1.3),(540,1700,1.2)])+'</g>'
awan_tirai=awan_tirai.replace('fill="#FFF6E4"','style="fill:var(--a)"').replace('fill="#FFFEFA"','style="fill:var(--b)"').replace('fill="#F3DFC0"','style="fill:var(--c)"')
defs=t7[t7.index('<defs>'):t7.index('</defs>')].replace('{','{').replace('}','}')+'<clipPath id="hurufz"><text class="t" x="540" y="745" font-size="150" text-anchor="middle">Zamzam</text></clipPath><radialGradient id="hangat"><stop offset="0" stop-color="#FFE2A3" stop-opacity=".95"/><stop offset="1" stop-color="#FFE2A3" stop-opacity="0"/></radialGradient><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6E6BA8"/><stop offset=".5" stop-color="#E79A86"/><stop offset="1" stop-color="#B8798F"/></linearGradient></defs>'
urut=[2,1]+list(range(3,13))
svg=f'<svg id="s" viewBox="0 0 1080 1920" width="1080" height="1920">{defs}'+''.join(f'<g id="ad{n}">{A_[n]}</g>' for n in urut)+'<g id="angin"></g>'+f'<g id="ombak"><path id="ob1" fill="{AD}"/><path id="ob2" fill="{AIR}"/></g>{awan_tirai}</svg>'
J7=t7[t7.index("const WAKTU="):t7.index("grainOn(.1);")]
J7=J7[:J7.index("const SCENE=")]+'return function(t){\n'+J7[J7.index("frame(t){")+9:J7.rindex(" }};")]+'\n JD.style.opacity=E.out(seg(t,WAKTU.judul,WAKTU.judul+.5));JD.style.transform=`translateY(${(1-E.out(seg(t,WAKTU.judul,WAKTU.judul+.5)))*40}px)`;\n};'
def r7(a,b):
    global J7
    assert J7.count(a)==1,('J7',a,J7.count(a));J7=J7.replace(a,b)
r7("shafa:[2.2,3.7]","shafa:[2.65,4.0]");r7("[[5.2,6.6],","[[5.75,7.0],");r7("[7.1+i*1.04,7.1+i*1.04+.84]","[7.45+i*1.04,7.45+i*1.04+.84]");r7("judul:8.9","judul:9.6");r7("seg(t,12.2,15)","seg(t,12.8,15.5)")
ids=re.findall(r'\sid="([^"]+)"',svg);assert len(ids)==len(set(ids)),[i for i in ids if ids.count(i)>1]
open(D+'scene.html','w').write(f"""<!--@TITLE Air Zamzam (uji gerak tanpa suara)-->
<!--@RASIO 9:16-->
<!--@HEAD-->
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Baloo+2:wght@800&family=Nunito:wght@800&display=block">
<style>
#stage{{background:#F3C88C}}#s{{position:absolute;inset:0}}.t,.judul{{font-family:'Baloo 2';font-weight:800}}.s{{font-family:Nunito;font-weight:800}}
#mfSub{{text-shadow:0 0 10px #FFF1D4,0 0 22px #FFF1D4!important}}#mfSub.malam{{color:#FFF8E8!important;text-shadow:0 0 12px #4A3550,0 0 24px #4A3550!important}}#mfSub.malam .sw{{color:#FFF8E8!important}}#mfSub.hangat{{color:#FFF3DF!important;text-shadow:0 0 12px #7A3F1F,0 0 24px #7A3F1F!important}}#mfSub.hangat .sw{{color:#FFF3DF!important}}
.judul{{position:absolute;left:70px;width:860px;text-align:center;font-size:84px;line-height:1.1;color:{INK};opacity:0;text-shadow:0 0 22px #FFF1D4}}
</style>
<!--@BODY-->
{svg}
<div class="judul" id="tJudul" style="top:585px">Hitung bersama!</div><div class="judul" id="j1" style="top:410px;font-size:76px">Air apa yang mengalir ribuan tahun?</div><div class="judul" id="j5" style="top:650px;font-size:58px;color:#FFF8E8;text-shadow:0 0 22px #4A3550">Doanya ada di QS. Ibrahim: 37</div>
<!--@SCRIPT-->
const DUR={json.dumps(DUR)},MULAI={json.dumps(MUL)},KATA_={json.dumps(KATA,ensure_ascii=False)},VO_={json.dumps(VO,ensure_ascii=False)};
const AD='{AD}',AIR='{AIR}',AL='{AL}',CREAM='{CREAM}';
const id=i=>document.getElementById(i),tr=(e,x=0,y=0,s=1,r=0,cx=0,cy=0)=>(typeof e==='string'?id(e):e).setAttribute('transform',`translate(${{x}} ${{y}}) translate(${{cx}} ${{cy}}) rotate(${{r}}) scale(${{s}}) translate(${{-cx}} ${{-cy}})`);
const frame7=(()=>{{{J7}}})();
"""+open(AKAR+'P1-S01-air-di-lembah-kering/sumber/utuh4.js').read())
