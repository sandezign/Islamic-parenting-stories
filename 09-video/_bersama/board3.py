import pathlib;AKAR=str(next(p for p in pathlib.Path(__file__).resolve().parents if p.name=='09-video'))+'/';SP=AKAR+'_bersama/'
import re,math,html,random
src=open(SP+'board2.py').read()
exec(src[:src.index("corner=")])           # palet dan bentuk dasar
BR,GOLD,CREAM,TEAL='#B5532E','#E0A030','#FFF8E8','#2F6F73'
SUB='s'
def val(s_=A,s=1,x=0,y=0,f='saturate(1.55) brightness(1.1) contrast(.94)',tint='url(#sky)'):
    return img(s_,s,x,y,f)+f'<rect width="1080" height="1920" fill="{tint}" style="mix-blend-mode:multiply"/>'
def cloud(x,y,s=1,c='#FFFDF6',o=.95):
    return f'<g transform="translate({x} {y}) scale({s})" opacity="{o}"><path d="M-150,40 Q-195,40 -190,0 Q-180,-42 -130,-34 Q-110,-95 -45,-82 Q0,-130 60,-88 Q120,-95 128,-36 Q185,-38 188,6 Q186,40 145,40 Z" fill="{c}"/><path d="M-150,40 Q-195,40 -190,6 Q-120,30 0,18 Q110,30 188,6 Q186,40 145,40 Z" fill="#F3DFC0"/></g>'
def sun(x,y,r=85): return el(x,y,r*1.45,r*1.45,'#FFE2A0',.5)+el(x,y,r,r,'#FFC95C')+el(x-r*.25,y-r*.25,r*.45,r*.4,'#FFDD8E')
def star(x,y,r,c='#FFE7A8'):
    return path(f'M{x},{y-r} Q{x+r*.2},{y-r*.2} {x+r},{y} Q{x+r*.2},{y+r*.2} {x},{y+r} Q{x-r*.2},{y+r*.2} {x-r},{y} Q{x-r*.2},{y-r*.2} {x},{y-r} Z',c)
def stone(x,y,w,h,c=PALE,d=ROCK):
    return el(x,y+4,w*.56,h*.2,INK,.22)+path(f'M{x-w/2},{y} Q{x-w*.52},{y-h*.8} {x-w*.12},{y-h} Q{x+w*.42},{y-h*.98} {x+w/2},{y} Z',c)+path(f'M{x+w*.02},{y-h} Q{x+w*.42},{y-h*.98} {x+w/2},{y} L{x-w*.08},{y} Q{x+w*.2},{y-h*.5} {x+w*.02},{y-h} Z',d,.75)
def peb(seed,n,y0,y1):
    r=random.Random(seed);return ''.join(stone(r.randint(60,1020),r.randint(y0,y1),r.randint(70,120),r.randint(18,28),r.choice([PALE,'#B59F7C','#A08A6C']),r.choice([ROCK,'#7C6A52'])) for _ in range(n))
def bub(x,y,r): return el(x,y,r,r,'#D8F3F8',.75)+el(x,y,r*.78,r*.78,AIR,.35)+el(x-r*.32,y-r*.35,r*.22,r*.17,'#fff')
def med(ar,lat,x,y,r,c):                  # lingkaran nama: tanpa wajah dan tanpa bentuk tubuh
    rays=''.join(el(x+math.cos(a)*r*1.2,y+math.sin(a)*r*1.2,r*.035,r*.035,CREAM) for a in [i*math.tau/20 for i in range(20)])
    return el(x,y,r*1.7,r*1.7,'url(#halo)')+rays+el(x,y,r,r,c)+el(x,y,r*.9,r*.9,CREAM)+f'<circle cx="{x}" cy="{y}" r="{r*.81}" fill="none" stroke="{c}" stroke-width="{r*.03}"/>'+f'<text x="{x}" y="{y+r*.2}" font-family="Amiri" font-weight="700" font-size="{r*(.72 if len(ar)<6 else .56)}" fill="{INK}" text-anchor="middle" direction="rtl" lang="ar">{ar}</text>'+f'<text class="s" x="{x}" y="{y+r*1.0+50}" font-size="44" fill="{INK}" text-anchor="middle" stroke="{CREAM}" stroke-width="9" stroke-linejoin="round" paint-order="stroke">{lat}</text>'
IB=lambda x,y,r=125:med('إبراهيم','Nabi Ibrahim',x,y,r,TEAL)
HJ=lambda x,y,r=125:med('هاجر','Hajar',x,y,r,BR)
IS=lambda x,y,r=90:med('إسماعيل','Ismail',x,y,r,GOLD)
def cap(lines,y,size=58,c=INK,x=540,a='middle'): return tx(lines,y,size,c,x,a,1.18)
def balon(x,y,w,lines,tail,size=50):
    h=len(lines)*size*1.22+64
    tw=path(f'M{tail[0]-26},{y+h-8} Q{tail[0]},{y+h+24} {tail[1]},{y+h+52} Q{tail[0]+34},{y+h+26} {tail[0]+44},{y+h-8} Z',CREAM)
    return tw+f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="46" fill="{CREAM}"/>'+''.join(f'<text class="s" x="{x+w/2}" y="{y+32+size*.92+i*size*1.22}" font-size="{size}" fill="{INK}" text-anchor="middle">{l}</text>' for i,l in enumerate(lines))
def kantong(x,y,s,full=1):
    if full: g=(el(0,4,150,20,INK,.28)+path('M-140,0 Q-175,-120 -70,-185 L70,-185 Q175,-120 140,0 Q0,22 -140,0 Z','#C17A45')+path('M62,-185 L70,-185 Q175,-120 140,0 Q90,12 40,13 Q120,-70 62,-185 Z','#98592E')
      +''.join(el(a,b,32,21,c,1,r)+el(a-9,b-7,9,5,'#B5683F',1,r) for a,b,r,c in [(-48,-205,-22,'#6E3219'),(46,-204,22,'#6E3219'),(0,-222,4,'#823D20')])+path('M-82,-190 Q0,-166 82,-190 L78,-160 Q0,-138 -78,-160 Z','#F2C879')+''.join(el(a,b,26,17,'#6E3219',1,r)+el(a-7,b-6,8,4,'#B5683F') for a,b,r in [(185,-4,12),(232,6,-10)]))
    else: g=el(0,4,160,18,INK,.28)+path('M-150,0 Q-140,-52 -60,-48 Q0,-78 62,-46 Q140,-48 150,0 Q0,16 -150,0 Z','#B98A63')+path('M20,-62 Q45,-56 62,-46 Q140,-48 150,0 Q90,9 30,9 Q85,-30 20,-62 Z','#8F6646')+path('M-60,-48 Q0,-30 62,-46 L58,-32 Q0,-16 -56,-34 Z','#F2C879')
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
def wadah(x,y,s,full=1):
    b='M-150,0 Q-200,-130 -75,-205 Q-42,-225 -38,-270 L38,-270 Q42,-225 75,-205 Q200,-130 150,0 Q0,24 -150,0 Z'
    g=el(0,4,165,20,INK,.28)+path(b,'#D3935A')+path('M38,-270 Q42,-225 75,-205 Q200,-130 150,0 Q100,14 50,15 Q140,-90 22,-215 L20,-270 Z','#A86A39')+path('M-46,-282 H46 Q54,-282 54,-270 Q54,-256 46,-256 H-46 Q-54,-256 -54,-270 Q-54,-282 -46,-282 Z','#7A4526')
    if full: g+=path('M0,-165 Q62,-88 50,-58 Q36,-22 0,-22 Q-36,-22 -50,-58 Q-62,-88 0,-165 Z',AIR)+el(-18,-66,9,17,'#E4F8FB',1,18)
    else: g=el(0,4,170,18,INK,.28)+path('M-165,0 Q-150,-70 -50,-62 Q40,-96 96,-58 L150,-82 L168,-50 L120,-28 Q150,-14 150,0 Q0,18 -165,0 Z','#B98A63')+path('M20,-76 Q66,-78 96,-58 L150,-82 L168,-50 L120,-28 Q150,-14 150,0 Q90,9 20,10 Q90,-36 20,-76 Z','#8F6646')+path('M-60,-44 Q-38,-18 -60,-8 Q-82,-18 -60,-44 Z','none')
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
def air(y,c=AIR): return path(f'M0,{y} Q135,{y-34} 270,{y} T540,{y} T810,{y} T1080,{y} V1920 H0 Z',c)
def bintik(y0,y1,n,seed):
    r=random.Random(seed);return ''.join(path(f'M{x},{y} q{w/2},-14 {w},0 q{-w/2},10 {-w},0 Z',AL,.6) for x,y,w in [(r.randint(0,900),r.randint(y0,y1),r.randint(90,240)) for _ in range(n)])
tepi=stone(60,1930,420,250,'#6E7770',ROCK)+stone(1030,1930,380,290,'#6E7770',ROCK)+stone(300,1930,210,110,PALE,ROCK)+stone(800,1930,190,90,'#B59F7C','#7C6A52')
P={}
P[1]=val(A,1.15,-80,-420)+sun(250,290)+cloud(760,300,.8)+cloud(250,520,.5)+air(1120,AD)+air(1165)+bintik(1230,1860,14,3)+''.join(el(540,1450,(5-i)*88,(5-i)*27,AL if i%2==0 else AIR) for i in range(5))+''.join(bub(*b) for b in [(250,1290,30),(330,1225,18),(800,1300,36),(870,1220,20),(690,1650,26),(400,1690,20)])+tepi+cap(['Air apa yang mengalir','ribuan tahun?'],640,66)
P[2]=val(A)+sun(820,360,100)+cloud(250,330)+cloud(620,620,.55)+peb(5,11,1330,1780)+path('M500,1920 Q560,1800 500,1700 Q455,1620 520,1540 L526,1541 Q470,1620 530,1700 Q610,1800 570,1920 Z',AIR)+bub(470,1600,14)+bub(590,1740,18)
P[3]=val(A,1.15,-80,-160)+sun(880,280,80)+cloud(260,330,.9)+cloud(680,520,.5)+IB(270,860,140)+HJ(620,880,140)+IS(880,960,95)+peb(9,7,1660,1840)+kantong(360,1560,1.0)+wadah(770,1570,1.0)
P[4]=val(A,1.6,-300,-60)+cloud(820,270,.7)+cloud(220,360,.5)+balon(80,690,820,['“Kalau begitu, Allah tidak','akan menelantarkan kami.”'],(270,250),58)+HJ(255,1100,145)+IB(805,1140,130)
P[5]=val(A,1.1,-50,-40,'saturate(1.3) brightness(1)','url(#dusk)')+path('M760,230 A105,105 0 1 0 860,395 A86,86 0 1 1 760,230 Z','#FFE7A8')+''.join(star(*s) for s in [(180,260,26),(360,410,16),(560,240,20),(930,560,16),(250,600,14),(660,560,12)])+cloud(220,900,.55,'#FFD9B8',.8)+''.join(el(x,y,r,r*.6,CREAM,.75) for x,y,r in [(230,1620,13),(300,1540,12),(385,1470,11),(470,1405,10),(545,1345,9),(605,1290,8)])+IB(680,1080,115)+cap(['Doanya ada di QS. Ibrahim: 37'],740,48,CREAM)
P[6]=val(A,1.15,-80,-160,'saturate(.55) brightness(1.02)','#EFE3D2')+cloud(250,330,.8,'#F4EFE6',.8)+cloud(790,470,.6,'#F4EFE6',.8)+HJ(400,900,145)+IS(740,960,100)+peb(9,7,1660,1840)+kantong(350,1560,1.0,0)+wadah(750,1570,1.0,0)+cap(['Airnya habis…'],700,60)
dots=''.join(el(250+580*t,1180+150*math.sin(math.pi*t),8,8,CREAM) for t in [i/16 for i in range(17)])
num=lambda n,x,y:el(x,y+6,56,56,INK,.2)+el(x,y,56,56,AIR if n==7 else CREAM)+el(x-18,y-26,15,9,'#fff',.8,-30)+f'<text class="t" x="{x}" y="{y+21}" font-size="60" fill="{"#fff" if n==7 else INK}" text-anchor="middle">{n}</text>'
plang=lambda t,x,y:f'<rect x="{x-8}" y="{y}" width="16" height="110" fill="#7A4526"/><rect x="{x-110}" y="{y-40}" width="220" height="78" rx="22" fill="#C17A45"/><text class="t" x="{x}" y="{y+17}" font-size="50" fill="{CREAM}" text-anchor="middle">{t}</text>'
P[7]=val(A)+sun(540,300,80)+cloud(200,400,.7)+cloud(880,520,.6)+dots+plang('Shafa',190,1000)+plang('Marwah',890,1000)+HJ(540,1230,135)+''.join(num(n,110+(n-1)*143,1520+(16 if n%2 else -14)) for n in range(1,8))+cap(['Hitung bersama!'],760,62)
kolam=path('M50,1500 Q110,1370 400,1385 Q700,1345 960,1420 Q1095,1480 1020,1610 Q900,1740 620,1710 Q400,1765 200,1690 Q10,1620 50,1500 Z',AD)+path('M105,1500 Q180,1400 430,1412 Q700,1375 925,1448 Q1030,1500 960,1588 Q840,1680 610,1662 Q410,1712 240,1645 Q75,1590 105,1500 Z',AIR)
muncrat=path('M350,1510 Q340,1400 430,1400 Q440,1310 530,1325 Q610,1280 655,1360 Q745,1370 735,1450 Q790,1470 770,1515 Q560,1565 350,1510 Z',AD)+path('M395,1508 Q395,1430 465,1430 Q485,1355 550,1368 Q615,1335 640,1400 Q705,1415 695,1475 Q725,1490 715,1512 Q560,1548 395,1508 Z',AL)+path('M455,1500 Q465,1450 525,1440 Q585,1410 605,1460 Q640,1475 625,1500 Q540,1520 455,1500 Z','#E4F8FB')
P[8]=val(A,1.15,-80,-160)+sun(850,300,90)+cloud(240,330,.9)+HJ(260,900,140)+IS(810,950,100)+kolam+bintik(1470,1640,6,2)+muncrat+''.join(bub(*b) for b in [(440,1260,22),(530,1200,15),(640,1250,27),(590,1150,12),(350,1335,15),(760,1330,18),(200,1560,20),(900,1540,24)])+peb(12,6,1790,1870)+cap(['Zamzam'],730,104,AD)
P[9]=f'<rect width="1080" height="1920" fill="#A9DFE8"/>'+cloud(230,240,.8)+cloud(850,330,.6)+air(760,AD)+air(805)+bintik(870,1860,18,8)+''.join(bub(*b) for b in [(150,700,30),(920,760,38),(860,680,18),(230,1500,28),(850,1560,34),(540,1640,22),(700,1480,16)])+f'<rect x="110" y="900" width="860" height="500" rx="60" fill="{CREAM}"/>'+''.join(f'<text class="s" x="540" y="{y}" font-size="{z}" fill="{c}" text-anchor="middle">{l}</text>' for y,z,c,l in [(975,42,AD,'Malaikat itu berkata'),(1055,52,INK,'“Janganlah kalian takut'),(1117,52,INK,'ditelantarkan. …'),(1200,52,INK,'Allah tidak menelantarkan'),(1262,52,INK,'ahli-Nya.”'),(1348,42,AD,'ahli-Nya = orang-orang-Nya')])+tepi
r=random.Random(4);ps=[]
for i in range(60):
    t=r.random()**.55;ps.append((1060+t*600,540+(r.random()-.5)*(260+t*800),.4+t*.72))
def jem(y,x,s,c): return el(x,y,26*s,6*s,INK,.18)+path(f'M{x-24*s},{y} Q{x-30*s},{y-78*s} {x-9*s},{y-92*s} L{x+9*s},{y-92*s} Q{x+30*s},{y-78*s} {x+24*s},{y} Z',c)+el(x,y-104*s,15*s,17*s,c)
crowd=''.join(jem(y,x,s,r.choice(['#7A5A48','#8E6B52','#5F6F6C','#A07E62'])) for y,x,s in sorted(ps))
cols=''
for i,s in enumerate([.3,.44,.66,1]):
    c=['#F3E6CC','#EEDDBD','#E8D2AA','#E0C595'][i]
    for sd in (-1,1):
        x=540+sd*530*s;cols+=f'<rect x="{x-38*s}" y="{1000-420*s}" width="{76*s}" height="{900*s}" rx="{18*s}" fill="{c}"/>'
    cols+=path(f'M{540-530*s},{1000-420*s} Q540,{1000-900*s} {540+530*s},{1000-420*s} L{540+480*s},{1000-400*s} Q540,{1000-820*s} {540-480*s},{1000-400*s} Z',c)
lamp=lambda x,y,s:f'<rect x="{x-2}" y="0" width="4" height="{y}" fill="#B08A4E"/>'+path(f'M{x-34*s},{y} Q{x-44*s},{y+64*s} {x},{y+84*s} Q{x+44*s},{y+64*s} {x+34*s},{y} Z','#FFD978')+path(f'M{x-38*s},{y} Q{x},{y-36*s} {x+38*s},{y} Z','#B08A4E')
P[10]='<rect width="1080" height="1920" fill="#FBF1DC"/>'+poly('0,1920 1080,1920 1080,1560 690,1050 390,1050 0,1560','#EBD8B4')+poly('300,1920 780,1920 600,1050 480,1050','#F6E8CB')+cols+lamp(180,330,1.1)+lamp(900,330,1.1)+crowd+med('محمد ﷺ','Nabi Muhammad ﷺ',540,480,135,TEAL)+cap(['Sa’i: berjalan antara Shafa dan Marwah'],790,44)
kucing=el(0,4,95,12,INK,.25)+path('M-70,0 Q-85,-110 -20,-128 Q50,-120 62,0 Z','#43302A')+el(-18,-150,50,44,'#43302A')+poly('-62,-168 -58,-216 -24,-190','#43302A')+poly('26,-168 24,-216 -10,-190','#43302A')+path('M55,-6 Q130,-20 118,-84 Q112,-104 98,-92 Q104,-40 50,-34 Z','#43302A')
SIL='#4A3048'
P[11]=('<rect width="1080" height="1920" fill="#F7B977"/><rect y="1380" width="1080" height="540" fill="#D98A4E"/>'+el(540,1640,470,120,'#F0D3A0')+el(540,1640,390,94,'#E77F5B')+el(540,1640,300,68,'#F0D3A0')
 +'<rect x="640" y="560" width="300" height="330" rx="150" fill="#FFF3D6"/><rect x="664" y="584" width="252" height="282" rx="126" fill="#3D6C8E"/>'+path('M770,650 A48,48 0 1 0 822,724 A40,40 0 1 1 770,650 Z','#FFE7A8')+star(860,680,14)+star(730,780,11)+star(850,790,10)
 +''.join(poly(f'{x},{470+d} {x+70},{470+d2} {x+42},{545+d}',c) for x,d,d2,c in [(60,0,8,'#E77F5B'),(150,10,16,'#2F9C95'),(240,18,22,'#FFF3D6'),(330,22,22,'#E0A030'),(420,22,18,'#E77F5B')])+'<path d="M40,468 Q280,505 520,486" stroke="#8A4F33" stroke-width="6" fill="none"/>'
 +'<rect x="150" y="1240" width="780" height="56" rx="26" fill="#A85F38"/><rect x="200" y="1290" width="48" height="330" rx="20" fill="#8A4A2B"/><rect x="832" y="1290" width="48" height="330" rx="20" fill="#8A4A2B"/>'
 +path('M236,1242 L226,1150 H316 L306,1242 Z','#E77F5B')+path('M270,1150 Q215,1110 226,1050 Q275,1075 271,1150 Z','#3F8F5E')+path('M271,1150 Q270,1060 322,1030 Q340,1095 272,1150 Z','#56A972')
 +path('M770,1242 V1170 H850 V1242 Z','#2F9C95')+poly('782,1172 776,1090 790,1072 800,1090 800,1172','#E0A030')+poly('812,1172 816,1080 830,1064 840,1082 834,1172','#E77F5B')
 +'<rect x="345" y="1210" width="110" height="30" rx="8" fill="#2F9C95"/><rect x="352" y="1182" width="98" height="28" rx="8" fill="#FFF3D6"/><rect x="346" y="1154" width="104" height="28" rx="8" fill="#E0A030"/>'
 +path('M405,1640 Q390,1330 470,1270 Q540,1235 610,1270 Q690,1330 675,1640 Q540,1670 405,1640 Z',SIL)+path('M450,1330 Q350,1290 384,1120 Q392,1085 428,1096 Q446,1106 438,1140 Q424,1230 510,1262 Z',SIL)+path('M630,1330 Q730,1290 696,1120 Q688,1085 652,1096 Q634,1106 642,1140 Q656,1230 570,1262 Z',SIL)+el(540,1150,92,100,SIL)
 +f'<g transform="translate(850 1660)">{kucing}</g>'+el(200,1690,62,62,'#E77F5B')+path('M140,1678 Q200,1640 261,1678 Q262,1700 259,1710 Q200,1672 141,1710 Z','#FFF3D6')+cap(['Sekarang, kita…'],360,66,'#6A2F1C'))
P[12]=val(A,1.25,-120,-60)+'<rect width="1080" height="300" fill="#FFE1B4" opacity="0"/>'+sun(860,300,80)+cloud(230,330,.8)+cloud(820,860,.5)+air(1600,AD)+air(1640)+bintik(1700,1880,6,5)+''.join(bub(*b) for b in [(180,1560,24),(260,1500,14),(880,1540,30),(800,1480,16)])+f'<rect x="130" y="600" width="820" height="470" rx="64" fill="{CREAM}" opacity=".94"/>'+cap(['Aku berusaha,','aku berdoa,',hi('Allah tidak meninggalkanku.')],710,58)+''.join(f'<text class="s" x="540" y="{y}" font-size="40" fill="#56605E" text-anchor="middle">{l}</text>' for y,l in [(950,'HR. Bukhari 3364 · QS. Ibrahim: 37')])+f'<text class="t" x="540" y="1025" font-size="46" fill="{BR}" text-anchor="middle">Satu Kisah, Satu Kebaikan</text>'
_b=open(SP+'board2.py').read()
_lama=dict(P);exec(open(SP+'hewan.py').read());exec(_b[_b.index("r=random.Random(4);crowd=''"):_b.index("P[12]=")]);_p10,_p11=P[10],P[11]
_p10=_p10[:_p10.index('<text')]+med('محمد ﷺ','Nabi Muhammad ﷺ',540,400,130,TEAL)+f'<text class="s" x="540" y="905" font-size="46" fill="{INK}" text-anchor="middle">Sa’i: berjalan antara Shafa dan Marwah</text>'
P[10]=_p10;P[11]=_p11[:_p11.index('<text')]+f''+kucing2(250,1790,1.05)+cap(['Sekarang, kita…'],420,66,'#FFF3DF')
NEED={1:('Latar ada','Batu bulat depan'),2:('Siap','Awan, matahari, kerikil dari kode'),3:('Latar ada','Kantong kurma, wadah air'),4:('Siap',''),5:('Siap','Bulan dan bintang dari kode'),6:('Latar ada','Versi kosong kedua benda'),7:('Siap','Papan nama dan angka dari kode'),8:('Siap','Air dan gelembung dari kode'),9:('Siap','Air dan gelembung dari kode'),10:('Belum ada','Koridor sa’i kosong'),11:('Belum ada','Kamar anak kosong'),12:('Siap','')}
MOVE=['Kamera mundur dari riak air, gelembung naik','Awan lewat, garis air hilang di celah batu','Nabi Ibrahim datang lebih dulu, Hajar menyusul, lalu Ismail. Kantong dan wadah air mendarat pelan','Balon ucapan bergantian, yang berbicara sedikit membesar','Lingkaran nama menjauh, langit menjadi malam, bintang muncul','Wadah mengempis, warna memudar sedikit','Lingkaran Hajar bergeser bolak-balik, angka muncul satu per satu','Pasir basah, air merembes, lalu melebar menjadi kolam','Ucapan lengkap muncul dalam tiga bagian','Jemaah berjalan dua arah, langkahnya berayun','Kamera mendekat saat anak berdoa, cahaya jendela menghangat','Air beriak pelan, awan lewat']
tail=src[src.index("rows={}"):]
tail=tail.replace('±94 detik','±117 detik').replace('Storyboard 2: Air Zamzam','Storyboard 3: Air Zamzam').replace('Tokoh tampil sebagai tulisan nama, bukan gambar orang.','Tokoh kisah tampil sebagai lingkaran nama Arab. Orang masa kini digambar sederhana tanpa detail wajah.').replace("family=Baloo+2:wght@800&family","family=Amiri:wght@700&family=Baloo+2:wght@800&family")
tail=tail.replace('<svg width="0" height="0" style="position:absolute">','<svg width="0" height="0" style="position:absolute"><defs><radialGradient id="halo"><stop offset=".5" stop-color="#FFF3CF" stop-opacity=".9"/><stop offset="1" stop-color="#FFF3CF" stop-opacity="0"/></radialGradient><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD3A3"/><stop offset=".45" stop-color="#FFF0D2"/><stop offset="1" stop-color="#FFF6E6"/></linearGradient><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6E6BA8"/><stop offset=".5" stop-color="#E79A86"/><stop offset="1" stop-color="#B8798F"/></linearGradient></defs>')
exec(tail)
