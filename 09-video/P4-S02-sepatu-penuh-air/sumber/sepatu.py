import pathlib;AKAR=str(next(p for p in pathlib.Path(__file__).resolve().parents if p.name=='09-video'))+'/';SP=AKAR+'_bersama/'
import re,math,random,html
src=open(SP+'board3.py').read();exec(src[:src.index("P={}\n")]);b3=open(SP+'board3.py').read();kp=open(AKAR+'P5-S04-teka-teki-pohon-kurma/sumber/kurma.py').read()
HJ_,HJT,HJL,BIRU,UNGU='#3E9B5B','#2C7345','#7CC48A','#3F6590','#83577C'
exec(kp[kp.index("# ---------- gambar"):kp.index("P={}\n")]);exec(kp[kp.index("def anak("):kp.index("P[11]=(")]);exec(b3[b3.index("kucing=el("):b3.index("SIL=")]);exec(open(SP+'hewan.py').read())
D=AKAR+'P4-S02-sepatu-penuh-air/'
N=[
(5,'Matahari besar dan terik. Tanah retak, udara bergelombang karena panas.','Pernah haus sekali?','[💬] "Pernah haus sekali, sampai tenggorokan kering?"','Angin panas','Matahari berdenyut, udara bergelombang'),
(9.5,'Lingkaran nama Nabi Muhammad ﷺ di atas. Di bawahnya, seorang lelaki berjalan di jalan yang panjang, tampak kehausan.','Kisah yang diceritakan Nabi ﷺ','[📜] "Nabi ﷺ pernah bercerita tentang seorang lelaki yang sedang dalam perjalanan. Ia sangat haus."','Angin','Lelaki berjalan pelan dengan tongkatnya, keringat menetes'),
(6.5,'Penampang sumur: lubang dalam berdinding batu, air di dasarnya. Lelaki itu minum dengan kedua tangannya di dasar sumur.','Sumur: lubang dalam yang ada airnya','[📜] "Ia menemukan sebuah sumur, lalu turun dan minum."','Tetes air bergema','Kamera turun ke dasar sumur, udara terasa sejuk'),
(8,'Lelaki itu muncul dari sumur dan melihat seekor anjing menjulurkan lidah dan menjilati tanah basah. Bentuknya bulat dan lembut, tidak menakutkan.','Tidak ada, cukup subtitle','[📜] "Saat naik, ia melihat seekor anjing menjulurkan lidah, menjilati tanah basah karena sangat haus."','Napas anjing pelan','Napas anjing naik turun, lidahnya bergerak'),
(8,'Lelaki itu di kiri, anjing di kanan. Balon ucapan menggantikan subtitle.','"Anjing ini sudah merasakan haus seperti yang tadi aku rasakan."','[📜] "Lelaki itu berkata, \'Anjing ini sudah merasakan haus seperti yang tadi aku rasakan.\'"','Angin pelan','Balon muncul, kamera mendekat ke anjing'),
(6.5,'Dasar sumur. Lelaki itu mencelupkan sepatu kulitnya sampai terisi air.','Tidak ada, cukup subtitle','[📜] "Ia turun lagi, lalu mengisi sepatu kulitnya dengan air."','Air mengisi sepatu','Sepatu tercelup, permukaan air di dalamnya naik'),
(9,'Lelaki itu memanjat dinding sumur sambil menggigit sepatu yang penuh air. Airnya menetes sedikit.','Tidak ada, cukup subtitle','[📜] "Ia menggigit sepatu itu sambil memanjat naik, lalu memberi minum anjing itu."','Tetes air, senandung vokal mulai','Lelaki naik sedikit demi sedikit, kamera ikut naik bersamanya'),
(10.5,'Panas mereda, langit menjadi sejuk. Lelaki itu menuangkan air dari sepatu, dan anjing minum dengan tenang. Tanpa berkas cahaya.','**Allah berterima kasih kepadanya dan mengampuninya**','[📜] "Nabi ﷺ bersabda, Allah berterima kasih kepadanya dan mengampuninya." [💬] "Artinya, Allah menghargai kebaikannya."','Senandung naik','Warna langit berubah dari panas ke sejuk'),
(13,'Para sahabat duduk, terlihat dari belakang, menghadap lingkaran nama Nabi Muhammad ﷺ. Pertanyaan lalu jawaban.','"Pada setiap makhluk yang hidup ada pahala."','[📜] "Para sahabat bertanya, apakah berbuat baik kepada hewan juga berpahala? Nabi ﷺ menjawab, \'Pada setiap makhluk yang hidup ada pahala.\'"','Senandung','Balon pertanyaan muncul, lingkaran nama menyala, lalu balon jawaban'),
(11.5,'Dua gelembung bertemu: di satu sisi lelaki itu, di sisi lain anjing. Tetes air yang sama ada di keduanya.','Empati = ikut merasakan','[💬] "Kenapa lelaki itu mau turun lagi? Ia ingat rasa hausnya sendiri. Ikut merasakan yang dirasakan makhluk lain, itu namanya empati."','Senandung lembut','Kedua gelembung mendekat sampai bersentuhan'),
(11.5,'**Masa kini:** teras rumah. Anak dan ibunya dilihat dari belakang, di depan mereka wadah air. Kucing minum dan burung hinggap.','Sumur itu dalam. Jangan turun, minta tolong orang dewasa.','[💬] "Sekarang, kita. Yuk, siapkan wadah air untuk kucing atau burung di depan rumah. Ajak Ayah atau Ibu, ya."','Kicau burung','Kucing datang lalu minum, burung hinggap'),
(7,'Kartu penutup di dekat sumur, langit sejuk, sepatu kulit di sampingnya.','Kebaikan kecil, untuk makhluk kecil, tetap dilihat Allah. · HR. Bukhari 2363 · Muslim 2244 · *Satu Kisah, Satu Kebaikan*','[💬] "Kebaikan kecil, untuk makhluk kecil, tetap dilihat Allah."','Senandung selesai','Riak air pelan')]
mm=lambda x:'%d:%02d'%divmod(int(x+.5),60);bersih=lambda s:re.sub(r'\[.*?\]\s*','',s)
TOT=sum(n[0] for n in N);t=0;tab=''
for i,(d,v,k,vo,au,_) in enumerate(N,1):
    w=len(re.findall(r"[\w'-]+",bersih(vo).replace('ﷺ','a b c d')));assert w/1.95<=d-.3,(i,w/1.95,d)
    tab+=f'| {i} | {mm(t)}–{mm(t+d)} | {v} | {k} | {vo} | {au} |\n';t+=d
KATA=sum(len(re.findall(r"[\w'-]+",bersih(n[3]))) for n in N);KAR=sum(len(bersih(n[3])) for n in N)
open(D+'naskah.md','w').write(f'''# Naskah Video: Sepatu Penuh Air untuk Anjing yang Haus

**Status: usulan, menunggu persetujuan founder.**
**Format:** 9:16 vertikal · **Durasi:** ±{TOT:.0f} detik (perkiraan dari tempo suara Aya di video Zamzam) · **VO:** {KATA} kata, ±{KAR} karakter
**Suara:** Aya, sama dengan video Air Zamzam
**Sumber:** `Islamic-parenting-stories/06-stories/P4-S02-sepatu-penuh-air/short-video.md` versi 0.2.1, `read-aloud.md`, dan `research.md`. Dokumen sumber belum diubah.
**Aturan:** `illustration-guidelines.md`, `short-video-guidelines.md`, `audio-guidelines.md`, `child-safety-guidelines.md`

Penanda (tidak dibacakan): [📜] fakta riwayat · [💬] narasi penjelas

| # | Waktu | Visual | Teks layar | Narasi VO | Audio |
|---|---|---|---|---|---|
{tab}
## Yang berubah dari naskah lama

| Perubahan | Alasan |
|---|---|
| **Pesan keselamatan** di adegan 11: ajak orang tua, jangan turun ke sumur | Anak bisa meniru turun ke sumur atau mendekati hewan sendirian. `child-safety-guidelines.md` meminta pesan seperti ini. |
| "Tidak ada ember" dihapus | Di naskah lama bertanda [📜], tetapi tidak ada di ringkasan riwayat pada `research.md`. |
| "Allah berterima kasih" dijelaskan: "Allah menghargai kebaikannya" | Anak bisa bingung. Penjelasannya dari catatan orang tua di `read-aloud.md`. |
| Empati dijelaskan (adegan 10) | Ini nilai utama kisahnya, tetapi dulu tidak disebut di video. |
| Adegan sumur dipecah: turun, mengisi sepatu, naik | Urutannya lebih mudah diikuti anak. |
| Lelaki itu digambar dengan wajah sederhana, tanpa nama | Ia tokoh umum, dan riwayat tidak menyebut namanya. Lingkaran nama Arab khusus untuk nabi dan istri nabi (`illustration-guidelines.md`). |
| Para sahabat digambar dari belakang, tanpa wajah | Keputusan founder. Perlu ditanyakan ke peninjau agama. |
| "Sekarang, kita" membuka adegan masa kini | Diminta di `illustration-guidelines.md`. |

## Batas yang dijaga

- Lelaki itu tidak diberi nama, tempat, atau zaman. Rautnya hanya haus, peduli, dan senang setelah menolong.
- Ia "berkata", bukan "berpikir", sesuai HR. Bukhari no. 2363.
- Versi tentang perempuan Bani Israil tidak dicampur.
- Anjing tidak ditempatkan di dekat lingkaran nama Nabi ﷺ.
- Anjing digambar lembut dan tidak menakutkan. Tidak ada anak yang menyentuh anjing di video.
- Tidak ada berkas cahaya di adegan 8.
- Cara bersuci dari air liur anjing tetap di caption untuk orang tua, tidak di video.

## Perlu diperiksa di dokumen sumber

`read-aloud.md` memuat kalimat "Ia tidak punya gelas atau ember" dan "kedua tangannya ia pakai untuk memanjat" dengan penanda [📜]. Keduanya tidak ada di ringkasan riwayat pada `research.md`. Perlu dicek ke teks hadis, dan bila tidak ada, penandanya diganti menjadi [💬].
''')
# ---------- gambar ----------
LL=lambda x,y,r=120:med('رجل','Seorang lelaki',x,y,r,'#A8623A')
panas="url(#panas)";sejuk="url(#sejuk)"
tnh=lambda y=1500,c='#E8BE80',d='#D3A365':tanah(y,c,d)
def retak(y):
    r=random.Random(5);o=''
    for _ in range(11):
        x=r.randint(0,1000);yy=r.randint(y,1880);p=f'M{x},{yy}'
        for k in range(4): x+=r.randint(30,70);yy+=r.randint(-34,34);p+=f' L{x},{yy}'
        o+=f'<path d="{p}" fill="none" stroke="#A8713C" stroke-width="{r.randint(6,11)}" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>'
    return o
def sumur(x,y,s=1):
    b='';r=random.Random(2)
    for row in range(3):
        for k in range(6):
            b+=f'<rect x="{-186+k*62+(row%2)*-14}" y="{-160+row*52}" width="58" height="46" rx="16" fill="{r.choice(["#A79F90","#958D7F","#B7AF9F"])}"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{el(0,6,236,30,INK,.24)}'+path('M-200,-160 L-190,0 Q0,40 190,0 L200,-160 Z','#7D766A')+f'<g>{b}</g>'+el(0,-164,212,48,'#C3BBAA')+el(0,-164,172,34,'#3A3F45')+path('M-120,-150 Q0,-128 120,-150 Q60,-134 0,-132 Q-60,-134 -120,-150 Z',AIR)+'</g>'
def sepatu(x,y,s=1,air=1,r=0):
    g=path('M-70,-230 L46,-230 Q52,-120 66,-84 Q150,-62 168,-22 Q172,4 146,6 L-62,6 Q-88,0 -80,-60 Z','#A8683C')+path('M-62,6 Q-88,0 -80,-60 Q-40,-30 60,-34 Q140,-34 168,-22 Q172,4 146,6 Z','#7F4A28')+path('M-76,-236 H52 Q62,-236 62,-222 Q62,-206 50,-206 H-74 Q-86,-206 -86,-222 Q-86,-236 -76,-236 Z','#C78B57')+''.join(f'<path d="M{-58+i*2},{-170+i*44} h34" stroke="#D9A672" stroke-width="7" stroke-linecap="round"/>' for i in range(3))
    if air: g+=el(-12,-236,62,17,AD)+el(-12,-239,52,12,AIR)+el(-26,-242,16,4,'#DDF5F9')
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{g}</g>'
tetes=lambda x,y,s=1:path(f'M{x},{y-26*s} Q{x+20*s},{y+2*s} {x+14*s},{y+14*s} Q{x},{y+28*s} {x-14*s},{y+14*s} Q{x-20*s},{y+2*s} {x},{y-26*s} Z',AIR)+el(x-5*s,y+6*s,3*s,6*s,'#E4F8FB')
def anjing(x,y,s=1,pose='jilat',flip=1):
    B,G,C='#D9A066','#B77C45','#F6DFBD'
    kaki=lambda a,c:path(f'M{a-24},-130 L{a-22},-8 Q{a-22},4 {a-6},4 H{a+22} Q{a+32},0 {a+24},-14 L{a+24},-130 Z',c)+path(f'M{a-23},-34 L{a-22},-8 Q{a-22},4 {a-6},4 H{a+22} Q{a+32},0 {a+24},-14 L{a+24},-34 Q{a},-24 {a-23},-34 Z',C)+grs(f'M{a+4},-8 v10 M{a+16},-8 v10','#C9A77C',4)
    ek=path('M-150,-200 Q-236,-250 -222,-318 Q-206,-336 -190,-316 Q-190,-262 -124,-236 Z',B)
    bd=path('M-160,-110 Q-176,-246 -70,-254 Q60,-262 128,-250 Q186,-236 178,-160 Q172,-92 110,-88 Q-30,-70 -110,-84 Q-156,-90 -160,-110 Z',B)+path('M-150,-120 Q-120,-96 0,-100 Q120,-100 176,-150 Q170,-92 110,-88 Q-30,-70 -110,-84 Q-146,-92 -150,-120 Z',C)
    bd+=el(-58,-206,52,36,G,.8)+el(62,-222,34,20,G,.8)+grs('M-146,-176 q10,12 4,24 M-128,-168 q10,12 4,24',G,6)+grs('M20,-118 q8,10 18,2 q8,10 18,2','#D9BE95',5)
    ek+=path('M-222,-318 Q-206,-336 -190,-316 Q-190,-298 -196,-286 Q-212,-286 -223,-294 Z',C)
    kep=path('M-74,-40 Q-80,-100 -6,-104 Q62,-102 74,-58 Q128,-48 132,-18 Q130,14 84,18 Q44,52 -20,40 Q-76,24 -74,-40 Z',B)+path('M58,-30 Q128,-50 132,-18 Q130,14 84,18 Q44,34 34,8 Q36,-20 58,-30 Z',C)+el(122,-28,17,13,'#3A2A22')+path('M-60,-88 Q-112,-70 -104,10 Q-92,44 -66,32 Q-40,0 -28,-76 Z',G)
    kep+=(f'<path d="M8,-44 q14,-14 28,0" stroke="#3A2A22" stroke-width="8" fill="none" stroke-linecap="round"/>' if pose!='duduk' else el(22,-44,10,12,'#3A2A22')+el(26,-49,3.5,4,'#fff'))
    ld=path('M86,14 Q112,10 112,18 L108,64 Q96,80 84,64 Z','#EE8E86')+grs('M98,24 L98,60','#D8706A',4)
    kep+=el(44,-8,15,9,'#F2877A',.55)+el(116,-33,5,3.5,'#8A756A')+grs('M-76,-60 Q-92,-20 -82,16','#9A6433',6,.8)+grs('M-16,-100 q-6,-18 8,-24 M0,-102 q2,-14 16,-16',B,9)+grs('M12,-72 q12,-10 24,-4','#9A6433',6)+grs('M84,18 Q104,16 114,2','#6B3A22',5)+''.join(el(a,b,2.6,2.6,'#C9A77C') for a,b in [(84,-12),(94,-4),(82,0)])
    hx,hy,hr={'jilat':(186,-118,34),'minum':(196,-110,40),'duduk':(176,-290,0)}[pose]
    leh=path({'duduk':'M90,-240 Q110,-310 150,-330 L214,-250 Q186,-190 160,-150 Z'}.get(pose,'M80,-246 Q150,-236 196,-168 L150,-80 Q110,-100 80,-130 Z'),B)
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{el(10,8,220,20,INK,.22)}{ek}{kaki(-110,G)}{kaki(90,G)}{bd}{kaki(-70,B)}{kaki(128,B)}{leh}<g transform="translate({hx} {hy}) rotate({hr})">{ld}{kep}</g></g>'
def dalam(turun):  # penampang sumur
    r=random.Random(9);o='<rect width="1080" height="1920" fill="#B98350"/>'+path('M0,0 H1080 V360 Q760,400 540,370 Q280,340 0,390 Z','#F3C583')+path('M0,372 Q280,322 540,352 Q760,382 1080,342 V420 Q760,460 540,430 Q280,400 0,450 Z','#DDA663')
    o+=''.join(el(r.choice([r.randint(40,190),r.randint(900,1040)]),r.randint(560,1860),r.randint(34,62),r.randint(16,26),'#A06E3D',.75) for _ in range(13))
    o+='<rect x="270" y="330" width="540" height="1600" fill="#4B5A60"/><rect x="330" y="330" width="420" height="1600" fill="#2F4148"/>'
    for sd in (0,1):
        for k in range(19): o+=f'<rect x="{256 if not sd else 752}" y="{336+k*86}" width="76" height="76" rx="22" fill="{r.choice(["#A79F90","#958D7F","#B7AF9F"])}"/>'
    return o+path('M330,1540 Q435,1510 540,1540 T750,1540 V1920 H330 Z',AD)+path('M330,1580 Q435,1552 540,1580 T750,1580 V1920 H330 Z',AIR)+''.join(path(f'M{x},{y} q50,-12 100,0 q-50,9 -100,0 Z',AL,.6) for x,y in [(380,1660),(560,1730),(420,1810)])
exec(open(SP+'tokoh.py').read())
burung=lambda x,y,s=1,c='#E77F5B',d='#C9603F':f'<g transform="translate({x} {y}) scale({s})">'+path('M-64,-20 L-110,-34 L-74,-54 Z',d)+path('M-70,-30 Q-60,-92 0,-94 Q60,-92 62,-40 Q52,0 -8,0 Q-58,0 -70,-30 Z',c)+path('M-40,-46 Q-6,-70 24,-38 Q0,-10 -40,-46 Z',d)+poly('58,-62 92,-50 58,-40','#F2B33D')+el(34,-64,13,14,'#fff')+el(36,-63,8,10,'#2B1B14')+el(33,-67,3,3.5,'#fff')+el(22,-44,9,6,'#FFF3DC',.6)+path('M-34,-8 Q10,8 52,-20 Q30,2 -8,0 Q-24,0 -34,-8 Z','#FFF3DC',.85)+grs('M-22,-44 q10,8 22,4 M-12,-32 q10,6 20,2',c,5)+grs('M-4,-92 q-4,-16 8,-20 M8,-92 q4,-12 14,-12',d,7)+'<path d="M-14,0 v22 M12,0 v22" stroke="#8A5230" stroke-width="7" stroke-linecap="round"/></g>'
mangkuk=lambda x,y,s=1:f'<g transform="translate({x} {y}) scale({s})">'+el(0,6,120,16,INK,.22)+path('M-116,-56 H116 L88,0 Q0,16 -88,0 Z','#2F9C95')+path('M30,-56 H116 L88,0 Q60,8 30,9 Z','#237A75')+el(0,-56,116,24,'#57BDB5')+el(0,-56,98,17,AIR)+el(-30,-60,26,5,AL)+'</g>'
pil=lambda ls,y,w=900,c=CREAM,k=INK,sz=44:f'<rect x="{540-w/2}" y="{y}" width="{w}" height="{30+len(ls)*54}" rx="{min(50,(30+len(ls)*54)/2)}" fill="{c}" opacity=".95"/>'+''.join(f'<text class="s" x="540" y="{y+56+i*54}" font-size="{sz}" fill="{k}" text-anchor="middle">{l}</text>' for i,l in enumerate(ls))
P={}
P[1]=kebun(1.1,-50,-40,panas)+el(540,780,360,360,'#FFD98A',.35)+sun(540,780,190)+tnh(1380)+retak(1440)+cap(['Pernah haus sekali?'],420,78)
P[2]=kebun(1.1,-50,-40,panas)+sun(880,280,86)+tnh(1480)+path('M120,1920 Q420,1700 300,1560 Q220,1440 520,1380 Q700,1340 760,1250 L790,1256 Q760,1370 560,1420 Q330,1480 400,1570 Q520,1720 330,1920 Z','#F6DDA8')+NM(300,640,120)+lelaki(540,1640,1.15,'jalan','haus')+pil(['Kisah yang diceritakan Nabi ﷺ'],400,740)
AR=path('M330,1580 Q435,1552 540,1580 T750,1580 V1920 H330 Z',AIR,.86)
P[3]=dalam(1)+lelaki(540,1760,.98,'minum','senang',1)+AR+''.join(tetes(*z) for z in [(470,1370,.6),(610,1400,.5)])+pil(['Sumur: lubang dalam','yang ada airnya'],190,560)
P[4]=kebun(1.1,-50,-40,panas)+sun(220,290,90)+cloud(840,330,.6)+tnh(1380)+lelaki(235,1422,.8,'peduli','peduli',1)+sumur(230,1430,.9)+el(860,1666,170,36,'#9C6B3C',.75)+''.join(tetes(x,y,.7) for x,y in [(1010,1600)])+anjing(620,1660,1.1,'jilat')
P[5]=kebun(1.1,-50,-40,panas)+sun(860,280,80)+tnh(1480)+balon(80,520,860,['“Anjing ini sudah merasakan haus','seperti yang tadi aku rasakan.”'],(250,220),52)+lelaki(270,1560,1.0,'peduli','peduli')+el(900,1726,110,24,'#9C6B3C',.75)+anjing(770,1720,1.0,'duduk',-1)
P[6]=dalam(1)+lelaki(500,1770,.98,'isi','tenang',1)+sepatu(650,1720,.72,1,-6)+path('M330,1600 Q435,1572 540,1600 T750,1600 V1920 H330 Z',AIR,.62)+''.join(bub(*z) for z in [(400,1500,18),(680,1470,24),(640,1400,13),(430,1420,12)])
P[7]=dalam(1)+lelaki(540,1270,.98,'panjat','tenang')+''.join(tetes(*z) for z in [(480,1350,.9),(600,1410,.75),(530,1480,.6)])
P[8]=kebun(1.1,-50,-40,sejuk,'saturate(1.1) brightness(1.12)')+cloud(230,290,.9)+cloud(840,350,.7)+tnh(1440,'#E6C48E','#CFA76E')+pil(['Allah berterima kasih kepadanya','dan mengampuninya'],520,920,CREAM,HJT,54)+lelaki(250,1590,1.0,'tuang','senang')+el(700,1706,160,32,AIR)+el(700,1702,122,21,AL,.7)+tetes(728,1590,.9)+tetes(722,1650,.7)+anjing(900,1715,.95,'minum',-1)
P[9]=kebun(1.1,-50,-40,sejuk,'saturate(1.1) brightness(1.12)')+cloud(170,230,.7)+tnh(1500,'#E6C48E','#CFA76E')+NM(540,480,145)+balon(130,760,820,['“Pada setiap makhluk','yang hidup ada pahala.”'],(410,410),60).replace('M384,','M384,')+f'<rect x="170" y="1060" width="740" height="150" rx="46" fill="#FFF3D6"/>'+''.join(f'<text class="s" x="540" y="{1122+i*56}" font-size="44" fill="{INK}" text-anchor="middle">{l}</text>' for i,l in enumerate(['Apakah berbuat baik kepada','hewan juga berpahala?']))+kelompok(540,1740,1.0)
P[10]=kebun(1.1,-50,-40,sejuk,'saturate(1.1) brightness(1.12)')+cloud(220,280,.8)+cloud(850,330,.6)+tnh(1560,'#E6C48E','#CFA76E')+pil(['Empati = ikut merasakan'],500,700,HJT,CREAM,50)+el(330,1010,262,262,CREAM,.92)+el(750,1010,262,262,CREAM,.92)+path('M540,853 Q640,1010 540,1167 Q440,1010 540,853 Z','#CDEBF1')+f'<g clip-path="url(#gl)">{lelaki(310,1390,.98,"peduli","peduli",1)}</g>'+anjing(800,1150,.68,'duduk',-1)+tetes(540,1010,2.1)
P[11]=('<rect width="1080" height="1920" fill="#F6D9A8"/><rect x="0" y="0" width="1080" height="1240" fill="#F3C98B"/>'+poly('0,0 1080,0 1080,250 0,330','#C97A4A')+poly('0,330 1080,250 1080,284 0,366','#A85F38')
 +'<rect x="620" y="520" width="300" height="720" rx="150" fill="#2F9C95"/><rect x="620" y="900" width="300" height="340" fill="#2F9C95"/><rect x="650" y="560" width="240" height="680" rx="120" fill="#237A75"/><circle cx="690" cy="960" r="15" fill="#F2C879"/>'
 +'<rect x="130" y="560" width="300" height="300" rx="36" fill="#FFF3D6"/><rect x="152" y="582" width="256" height="256" rx="24" fill="#BFE3EA"/><rect x="272" y="582" width="16" height="256" fill="#FFF3D6"/>'
 +'<rect y="1240" width="1080" height="680" fill="#D9A46A"/>'+poly('0,1240 1080,1240 1080,1290 0,1290','#B97F49')
 +''.join(f'<g transform="translate({x} 1240) scale(.95)">'+path('M-52,0 L-64,-92 H64 L52,0 Z','#E77F5B')+path('M0,-92 Q-86,-150 -70,-236 Q4,-196 0,-92 Z',HJT)+path('M0,-92 Q8,-210 84,-240 Q100,-146 0,-92 Z',HJ_)+'</g>' for x in (70,1010))
 +anak(300,1560,.95,'#83577C','#68425F',jilbab=('#F4E6CC','#DCC7A2'))+anak(600,1570,.68,'#2F6F73','#235457')+mangkuk(560,1760,1.25)+f''+kucing2(850,1790,1.25,-1,tilt=8)+burung(290,1770,1.05)
 +pil(['Sumur itu dalam. Jangan turun,','minta tolong orang dewasa.'],390,760))
P[12]=kebun(1.1,-50,-40,sejuk,'saturate(1.1) brightness(1.12)')+cloud(230,290,.9)+cloud(840,360,.6)+tnh(1440,'#E6C48E','#CFA76E')+sumur(640,1560,1.25)+sepatu(250,1650,1.0,1)+f'<rect x="100" y="520" width="880" height="440" rx="64" fill="{CREAM}" opacity=".96"/>'+cap(['Kebaikan kecil,','untuk makhluk kecil,',hi('tetap dilihat Allah.')],625,66)+f'<text class="s" x="540" y="862" font-size="40" fill="#56605E" text-anchor="middle">HR. Bukhari 2363 · Muslim 2244</text><text class="t" x="540" y="926" font-size="48" fill="{BR}" text-anchor="middle">Satu Kisah, Satu Kebaikan</text>'
# ---------- halaman ----------
E='';t=0
for i,(d,v,k,vo,au,gr) in enumerate(N,1):
    E+=f'<article><div class="f"><svg viewBox="0 0 1080 1920" role="img" aria-label="Sketsa adegan {i}">{P[i]}<rect width="1080" height="1920" filter="url(#g)" opacity=".16" style="mix-blend-mode:multiply"/></svg></div><h2><b>{i}</b><span>{mm(t)}–{mm(t+d)}</span></h2><p>{html.escape(bersih(vo).strip(chr(34)).replace(chr(34)+" "+chr(34)," "),quote=False)}</p><p class="m">Gerak: {gr}.</p></article>';t+=d
hal=kp[kp.index("exec(b3[b3.index(\"tail=src"):kp.index("H=H.replace('Storyboard 3")];exec(hal)
H=H.replace('Storyboard 3: Air Zamzam','Storyboard: Sepatu Penuh Air').replace('<title>Storyboard Air Zamzam','<title>Storyboard Sepatu Penuh Air')
H=re.sub(r'<p>Satu Kisah, Satu Kebaikan\..*?</p></header>',f'<p>Satu Kisah, Satu Kebaikan. 12 adegan, ±{TOT:.0f} detik, 9:16. Gayanya sama dengan dua video sebelumnya. Langit berubah dari panas menjadi sejuk setelah kebaikan terjadi. Subtitle belum digambar. Semua benda masih sketsa dari kode.</p></header>',H)
gr=lambda i,a,b,c:f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".5" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
H=H.replace('<linearGradient id="dusk"','<clipPath id="gl"><circle cx="330" cy="1010" r="262"/></clipPath><linearGradient id="dusk"')
H=H.replace('<linearGradient id="dusk"',gr('panas','#FF9E6B','#FFD08A','#F7C98C')+gr('sejuk','#8FCFD6','#D9EFE6','#F3EBD6')+'<linearGradient id="dusk"')
exec(H);assert H.count('<article')==12;open(D+'storyboard.html','w').write(H)
print('total',TOT,'kata',KATA,'karakter',KAR)
