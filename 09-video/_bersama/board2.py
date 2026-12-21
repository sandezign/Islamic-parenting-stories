import pathlib;AKAR=str(next(p for p in pathlib.Path(__file__).resolve().parents if p.name=='09-video'))+'/';SP=AKAR+'_bersama/'
import re,math,html,random
D=AKAR+'P1-S01-air-di-lembah-kering/'
A='assets/gambar/Misty%20Stone%20Valley%20at%20Dawn.png';B='assets/gambar/Quiet%20Rocky%20Valley%20in%20Morning%20Mist.png'
INK,ROCK,PALE,SAND,MIST,AIR='#1F2A2C','#4A5654','#8C8A7C','#C9B58F','#E6DDC8','#1FA2C4'
AD,AL='#16809C','#8BD3E2'
def img(src,s=1,x=0,y=0,f=''):
    return f'<image href="{src}" x="{x}" y="{y}" width="{1080*s}" height="{1920*s}" preserveAspectRatio="xMidYMid slice" style="filter:{f or "none"}"/>'
def poly(p,c,o=1): return f'<polygon points="{p}" fill="{c}" opacity="{o}"/>'
def el(x,y,a,b,c,o=1,r=0): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" opacity="{o}" transform="rotate({r} {x} {y})"/>'
def path(d,c,o=1): return f'<path d="{d}" fill="{c}" opacity="{o}"/>'
def tx(lines,y,size=100,c=INK,x=90,a='start',lh=1.05,f='t'):
    return ''.join(f'<text class="{f}" x="{x}" y="{y+i*size*lh}" font-size="{size}" fill="{c}" text-anchor="{a}">{l}</text>' for i,l in enumerate(lines))
hi=lambda s:f'<tspan fill="{AD}">{s}</tspan>'
corner=poly('0,1920 0,1600 130,1560 290,1690 360,1920',INK)+poly('0,1600 130,1560 290,1690 120,1680',ROCK)+poly('1080,1920 1080,1640 940,1600 800,1730 740,1920',INK)+poly('1080,1640 940,1600 800,1730 960,1715',ROCK)
def ripples(cx,cy,n=5,k=1): return ''.join(el(cx,cy,(n-i)*95*k,(n-i)*27*k,AL if i%2==0 else AIR,.75 if i%2==0 else 1) for i in range(n))
def strips(y0,y1,n,seed):
    r=random.Random(seed);o=''
    for i in range(n):
        y=y0+(y1-y0)*i/n+r.random()*20;x=r.random()*900;w=120+r.random()*260
        o+=path(f'M{x},{y} Q{x+w/2},{y-12} {x+w},{y} Q{x+w/2},{y+12} {x},{y}',r.choice([AL,AD]),.6)
    return o
slab=poly('40,1920 120,1440 420,1370 840,1390 1030,1470 1080,1920',PALE)+poly('40,1920 120,1440 1030,1470 1080,1920',ROCK)+poly('120,1440 420,1370 840,1390 1030,1470 560,1500',PALE)
def bag(full):
    if full:
        return (el(300,1448,190,24,INK,.45)+path('M150,1440 Q120,1250 235,1195 L365,1195 Q470,1255 440,1440 Z','#8A5A34')+path('M335,1195 L365,1195 Q470,1255 440,1440 L350,1440 Q400,1290 335,1195 Z','#5F3B22')
          +''.join(el(x,y,34,20,c,1,r) for x,y,r,c in [(245,1182,-20,'#5A2E18'),(300,1166,10,'#6E3A1E'),(352,1182,25,'#4A2413'),(492,1432,15,'#5A2E18'),(545,1444,-12,'#6E3A1E')]))
    return el(300,1448,200,20,INK,.45)+path('M120,1442 Q150,1372 250,1380 Q330,1350 395,1392 Q470,1400 480,1442 Z','#7C6A58')+path('M300,1442 Q340,1392 395,1392 Q470,1400 480,1442 Z','#554739')
def skin(full):
    if full:
        return (el(760,1466,190,24,INK,.45)+path('M610,1450 Q560,1290 690,1205 L720,1120 L800,1120 L826,1205 Q950,1290 905,1450 Z','#A77748')+path('M775,1120 L800,1120 L826,1205 Q950,1290 905,1450 L800,1450 Q860,1300 775,1120 Z','#75502F')
          +path('M712,1150 L806,1150 L812,1172 L706,1172 Z','#3F2818')+path('M618,1400 Q600,1340 625,1300 Q760,1322 893,1300 Q915,1350 902,1400 Q760,1425 618,1400 Z',AIR,.95)+path('M640,1318 Q760,1338 876,1318 Q760,1350 640,1318 Z',AL))
    return el(760,1466,200,20,INK,.45)+path('M560,1456 Q590,1392 690,1400 Q800,1362 880,1392 L950,1366 L962,1400 L905,1422 Q925,1440 930,1456 Z','#85786A')+path('M740,1456 Q800,1402 880,1392 L950,1366 L962,1400 L905,1422 Q925,1440 930,1456 Z','#5C5147')
def foot(x,y,r,s): return el(x,y,11*s,20*s,'#7A5F38',.85,r)
BR='#8E3B1F'
def nm(t,x,y,size,c=INK,o=1,w=None):
    w=w or len(t)*size*.52
    return f'<g opacity="{o}">'+poly(f'{x-w/2},{y+6} {x+w/2},{y+6} {x+w/2+size*.55},{y+size*.3} {x-w/2+size*.55},{y+size*.3}',INK,.28)+f'<text class="t" x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="middle" stroke="{MIST}" stroke-width="{size*.12}" stroke-linejoin="round" paint-order="stroke">{t}</text></g>'
P={}
P[1]=img(A,1.15,-80,-420)+f'<rect y="1120" width="1080" height="800" fill="{AIR}"/>'+path('M0,1120 H1080 V1150 Q800,1166 540,1148 T0,1156 Z',AD)+strips(1180,1900,16,3)+ripples(560,1440)+corner+tx(['Air apa yang','mengalir',hi('ribuan tahun?')],330,124)
P[2]=img(A)+path('M500,1920 Q560,1800 500,1700 Q455,1620 520,1540 L526,1541 Q470,1620 520,1700 Q600,1800 560,1920 Z',AIR)+tx(['Dulu, Makkah','hanyalah','lembah kering'],330,118)
P[3]=img(A,1.15,-80,-160)+nm('Nabi Ibrahim',360,1060,104)+nm('Hajar',770,1190,118,BR)+nm('Ismail',930,1290,70,BR)+f'<g transform="translate(70 560) scale(.72)">{bag(1)}{skin(1)}</g>'+tx(['Sekantong kurma,',hi('sewadah air')],330,108)
P[4]=img(A,1.6,-300,-60)+tx(['Hajar'],330,64,BR)+tx(['“Apakah Allah yang','memerintahkanmu','melakukan ini?”'],420,86)+tx(['Nabi Ibrahim'],760,64,INK,930,'end')+tx(['“Ya.”'],870,120,x=930,a='end')+tx(['Hajar'],1030,64,BR)+tx(['“Kalau begitu,',hi('Allah tidak akan'),hi('menelantarkan kami.”')],1120,86)
P[5]=img(B,1.08,-60,-60,'')+'<rect width="1080" height="1920" fill="#EC9A68" style="mix-blend-mode:multiply"/>'+nm('Nabi Ibrahim',350,1400,112,INK,.35)+nm('Nabi Ibrahim',650,1180,80)+tx(['Doa Nabi Ibrahim','diabadikan dalam','QS. Ibrahim [14]: 37'],330,92)
P[6]=img(A,1.15,-80,-160,'grayscale(.75) brightness(.93)')+nm('Hajar',420,1140,150,BR)+nm('Ismail',790,1200,96,BR)+f'<g transform="translate(70 560) scale(.72)">{bag(0)}{skin(0)}</g>'+tx(['Airnya habis…'],380,130)
f=''
for j,(x0,y0,x1,y1,bend) in enumerate([(250,1150,850,1130,70)]):
    for i in range(15):
        t=i/14;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t+bend*math.sin(math.pi*t);f+=foot(x,y+(9 if i%2 else -9),80,.8+.5*math.sin(math.pi*t))
nums=''.join(f'<circle cx="{x}" cy="{y}" r="46" fill="{AIR if n==7 else INK}"/><text class="t" x="{x}" y="{y+22}" font-size="64" fill="#fff" text-anchor="middle">{n}</text>' for n,x,y in [(2,120,950),(4,230,950),(6,340,950),(1,620,820),(3,730,820),(5,840,820),(7,950,820)])
P[7]=img(A)+f+nums+nm('Hajar',560,1400,130,BR)+poly('330,1365 250,1365 250,1335 190,1380 250,1425 250,1395 330,1395',BR)+poly('780,1365 860,1365 860,1335 920,1380 860,1425 860,1395 780,1395',BR)+tx(['Shafa'],1080,66,'#fff',70)+tx(['Marwah'],960,66,'#fff',785,'middle')+tx(['Bolak-balik,',hi('tujuh kali')],300,118)+tx(['Hitung bersama!'],560,72)
spl=path('M330,1500 Q350,1410 420,1420 Q440,1330 520,1345 Q600,1290 650,1370 Q740,1380 735,1450 Q790,1470 780,1510 Q560,1560 330,1500 Z',AD)+path('M375,1500 Q400,1440 455,1445 Q480,1375 545,1385 Q610,1350 635,1415 Q700,1425 700,1480 Q730,1490 725,1510 Q560,1545 375,1500 Z',AIR)+path('M440,1490 Q470,1430 530,1425 Q590,1405 605,1455 Q640,1470 630,1495 Q540,1515 440,1490 Z',AL)
dr=''.join(el(x,y,r,r*1.25,AIR) for x,y,r in [(470,1290,12),(610,1255,10),(690,1320,13),(395,1370,9),(555,1225,8)])
P[8]=img(A,1.7,-330,-1000)+path('M60,1500 Q140,1370 420,1385 Q700,1350 960,1430 Q1080,1480 1010,1600 Q900,1720 620,1700 Q420,1760 220,1680 Q20,1620 60,1500 Z',AD)+path('M120,1495 Q200,1400 440,1410 Q700,1380 920,1450 Q1010,1500 950,1580 Q840,1670 610,1655 Q420,1700 250,1640 Q90,1590 120,1495 Z',AIR)+ripples(540,1560,4,.9)+spl+dr+f'<rect width="1080" height="980" fill="{MIST}" opacity=".0"/>'+nm('Hajar',220,1310,112,BR)+nm('Ismail',870,1320,78,BR)+tx(['Seorang malaikat','menggali, dan air','pun memancar'],310,92)+tx([hi('Zamzam')],760,190)
P[9]=f'<rect width="1080" height="1920" fill="{AD}"/>'+path('M0,1250 Q300,1210 600,1250 T1080,1240 V1920 H0 Z',AIR)+strips(1260,1900,16,8)+strips(200,1200,8,5).replace(AL,'#1B8BA8')+corner+tx(['Malaikat'],235,58,'#CDEFF6')+tx(['“Janganlah kalian','takut ditelantarkan.'],330,88,'#fff')+tx(['Di sini ada Rumah Allah','yang akan dibangun oleh','anak ini dan ayahnya,'],590,70,'#E9F7FA')+tx(['dan Allah tidak','menelantarkan ahli-Nya.”'],890,82,'#fff')+tx(['ahli-Nya = orang-orang-Nya'],1110,52,'#CDEFF6',f='s')
r=random.Random(4);crowd=''
for i in range(90):
    t=r.random()**.6;y=1010+t*420;x=540+(r.random()-.5)*(260+t*760);s=.35+t*.75
    crowd+=(y,x,s) and f'<g data-y="{y:.0f}">'+path(f'M{x-13*s},{y} Q{x-15*s},{y-44*s} {x},{y-48*s} Q{x+15*s},{y-44*s} {x+13*s},{y} Z',r.choice(['#F4EEE2','#FFFFFF','#E3DACA','#6E6A63','#F4EEE2']))+el(x,y-56*s,8*s,9*s,'#8C6B4E')+'</g>'
cols=''
for i,s in enumerate([1,.66,.44,.3]):
    for sd in (-1,1):
        x=540+sd*520*s;cols+=poly(f'{x-34*s},{1000-520*s} {x+34*s},{1000-520*s} {x+34*s},{1000+460*s} {x-34*s},{1000+460*s}',['#CFC3AD','#D8CDB8','#E0D6C3','#E6DDC8'][i])
P[10]=f'<rect width="1080" height="1920" fill="#EFE7D6"/>'+poly('0,0 1080,0 700,860 380,860','#DDD1BB')+poly('0,1920 1080,1920 1080,1480 690,1000 390,1000 0,1480','#D9CDB6')+poly('330,1920 750,1920 600,1000 480,1000','#E9E0CE')+''.join([cols])+crowd+tx(['Nabi Muhammad ﷺ bersabda,','dari kisah inilah berasal'],270,62)+tx([hi('ibadah sa’i')],490,140)+tx(['Sa’i = berjalan antara','Shafa dan Marwah'],600,56,f='s')
P[11]=('<rect width="1080" height="1920" fill="#B5622F"/>'+poly('0,0 1080,0 1080,1300 0,1300','#C97A3F')+poly('0,1300 1080,1300 1080,1920 0,1920','#5A3222')
 +poly('700,760 960,760 960,1080 700,1080','#5A3222')+poly('718,778 942,778 942,1062 718,1062','#F2CF95')+poly('822,778 838,778 838,1062 822,1062','#5A3222')
 +poly('0,1300 420,1300 760,1920 120,1920','#E9A052',.35)+poly('120,1260 960,1260 1000,1330 80,1330','#7A4528')+poly('130,1330 180,1330 180,1800 130,1800','#4A2819')+poly('900,1330 950,1330 950,1800 900,1800','#4A2819')
 +poly('230,1258 260,1030 285,1030 270,1258',INK)+poly('180,1040 225,940 335,940 380,1040',INK)
 +poly('620,1245 760,1225 770,1255 630,1262','#FFF6E5')+poly('760,1225 900,1245 890,1262 770,1255','#F0E2C8')
 +path('M400,1800 Q385,1370 455,1290 Q540,1245 625,1290 Q695,1370 680,1800 Z','#2F6F73')+path('M590,1275 Q695,1340 680,1800 L600,1800 Q640,1450 590,1275 Z','#235457')
 +path('M410,1400 Q330,1330 350,1200 L392,1196 Q395,1290 470,1330 Z','#2F6F73')+path('M670,1400 Q750,1330 730,1200 L688,1196 Q685,1290 610,1330 Z','#235457')+el(370,1180,27,34,'#B98058',1,-14)+el(710,1180,27,34,'#B98058',1,14)
 +el(540,1170,98,108,'#B98058')+path('M440,1190 Q425,1055 540,1048 Q655,1055 640,1190 Q620,1262 540,1266 Q460,1262 440,1190 Z','#2B1B14')
 +tx(['Sekarang, kita…'],320,112,'#FFF3DF')+tx(['Berusaha + berdoa','= <tspan fill="#FFE2A3">tawakal</tspan>'],470,92,'#FFF3DF'))
P[12]=img(A,1,0,200)+f'<rect width="1080" height="700" fill="#E9DBC1"/>'+path('M0,1560 Q300,1500 560,1570 T1080,1530 V1556 Q820,1610 560,1600 T0,1590 Z',AIR)+tx(['Aku berusaha,','aku berdoa,',hi('Allah tidak'),hi('meninggalkanku.')],330,112)+tx(['Sumber: HR. Bukhari 3364','QS. Ibrahim: 37'],850,48,INK,f='s',lh=1.3)+tx(['Satu Kisah, Satu Kebaikan'],1060,56,AD)
NEED={1:('Latar ada','Batu tengah dan depan'),2:('Siap',''),3:('Latar ada','Kantong kurma, wadah air'),4:('Siap',''),5:('Siap','Latar diwarnai senja dengan kode'),6:('Latar ada','Versi kosong kedua benda'),7:('Siap','Jejak dan angka dari kode'),8:('Siap','Air dari kode'),9:('Latar ada','Batu depan dari adegan 1'),10:('Belum ada','Koridor sa’i masa kini'),11:('Belum ada','Kamar dan anak masa kini'),12:('Siap','')}
MOVE=['Kamera mundur dari riak air','Garis air hilang di celah batu','Tiga nama muncul saat disebut, lalu kantong dan wadah air','Nama pembicara muncul, lalu ucapannya','Tulisan Nabi Ibrahim mengecil karena menjauh, cahaya menjadi senja','Kedua nama tetap diam, air surut, warna memudar','Tulisan Hajar berpindah dari bukit ke bukit, jejak dan angka mengikuti','Air memancar di antara kedua nama, warna biru kembali','Ucapan muncul baris demi baris','Dorong masuk pelan dari kejauhan','Transisi ke warna hangat, belajar lalu berdoa','Garis air melintas, kamera tenang']
rows={}
for l in open(D+'naskah.md'):
    c=[x.strip() for x in l.split('|')]
    if len(c)>6 and c[1].isdigit(): rows[int(c[1])]=(c[2],re.sub(r'\[.*?\]\s*(?=")','',c[5]).replace('" "',' ').strip('"'))
assert len(rows)==12
E=''
for n in range(1,13):
    st,note=NEED[n];cl={'Siap':'ok','Latar ada':'mid','Belum ada':'no'}[st]
    E+=f'<article><div class="f"><svg viewBox="0 0 1080 1920" role="img" aria-label="Sketsa adegan {n}">{P[n]}<rect width="1080" height="1920" filter="url(#g)" opacity=".16" style="mix-blend-mode:multiply"/></svg></div><h2><b>{n}</b><span>{rows[n][0]}</span><i class="{cl}">{st}</i></h2><p>{html.escape(rows[n][1],quote=False)}</p><p class="m">Gerak: {MOVE[n-1]}.</p>'+(f'<p class="m">Gambar: {note}.</p>' if note else '')+'</article>'
H=f'''<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Storyboard Air Zamzam</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&family=Nunito:wght@500;700;800&display=swap"><style>
*{{box-sizing:border-box}}body{{margin:0;padding:40px;background:#F4EFE5;color:{INK};font:500 19px/1.4 Nunito,sans-serif}}h1{{font:800 48px/1.1 'Baloo 2';margin:0}}header p{{margin:6px 0 32px;max-width:70ch}}
main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr));gap:36px 28px}}.f{{border-radius:14px;overflow:hidden;aspect-ratio:9/16}}svg{{display:block;width:100%}}.t{{font-family:'Baloo 2';font-weight:800;letter-spacing:-.01em}}.s{{font-family:Nunito;font-weight:800}}
h2{{display:flex;align-items:center;gap:12px;margin:14px 0 6px;font:700 19px Nunito}}h2 b{{font:800 30px/1 'Baloo 2'}}h2 i{{margin-left:auto;font-style:normal;font-size:16px;font-weight:800}}.ok{{color:#1F6B45}}.mid{{color:#8A5200}}.no{{color:#A63A22}}article p{{margin:0 0 6px}}.m{{color:#56605E;font-size:17px}}</style></head><body>
<svg width="0" height="0" style="position:absolute"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".7" numOctaves="2" seed="3"/><feColorMatrix type="saturate" values="0"/></filter></svg>
<header><h1>Storyboard 2: Air Zamzam</h1><p>Satu Kisah, Satu Kebaikan. 12 adegan, ±94 detik, 9:16. Tokoh tampil sebagai tulisan nama, bukan gambar orang. Latar lembah memakai gambar Anda. Benda, air, dan orang masa kini masih sketsa untuk menunjukkan susunan, bukan gambar akhir.</p></header><main>{E}</main></body></html>'''
open(D+'storyboard.html','w').write(H)
