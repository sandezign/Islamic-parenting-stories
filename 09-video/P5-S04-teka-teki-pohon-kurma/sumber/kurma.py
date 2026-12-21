import pathlib;AKAR=str(next(p for p in pathlib.Path(__file__).resolve().parents if p.name=='09-video'))+'/';SP=AKAR+'_bersama/'
import re,math,random,html
src=open(SP+'board3.py').read();exec(src[:src.index("P={}\n")]);b3=open(SP+'board3.py').read()
D=AKAR+'P5-S04-teka-teki-pohon-kurma/'
HJ_,HJT,HJL='#3E9B5B','#2C7345','#7CC48A'
BIRU,UNGU='#3F6590','#83577C'
# ---------- naskah ----------
N=[ # durasi, visual, teks layar, VO, audio, gerak, gambar
(6,'Bayangan pohon tertutup awan dengan tanda tanya. Bintang kecil berkelip.','Pohon apa yang mirip orang muslim?','[💬] "Ayo main tebak-tebakan! Pohon apa yang mirip orang muslim?"','Angin lembut','Awan bergeser sedikit, pohonnya hampir terlihat, lalu tertutup lagi','Dari kode'),
(6.5,'Lingkaran nama Nabi Muhammad ﷺ menyala. Para sahabat duduk menghadapnya, terlihat dari belakang.','Sahabat: orang beriman yang belajar langsung dari Nabi ﷺ','[📜] "Nabi ﷺ pernah bertanya kepada para sahabat,"','Angin lembut','Lingkaran nama menyala, lalu para sahabat muncul','Dari kode'),
(11.5,'Pohon lain menguning dan daunnya jatuh. Di sebelahnya, pohon rahasia tetap hijau di balik awan. Kartu ucapan menggantikan subtitle.','Ucapan Nabi ﷺ, lengkap dalam tiga bagian','[📜] "\'Di antara pepohonan, ada satu pohon yang daunnya tidak gugur, dan ia seperti seorang muslim. Beritahukanlah kepadaku, pohon apakah itu?\'"','Gemerisik daun','Daun kuning jatuh satu per satu, yang hijau tetap','Dari kode'),
(8.5,'Beberapa pohon padang pasir muncul satu per satu, masing-masing dengan tanda tanya. Tanpa nama pohon, karena riwayat tidak menyebutkannya.','Kalau kamu, tebak apa?','[📜] "Para sahabat menyebut pohon-pohon yang tumbuh di padang pasir."','Senandung pelan','Pohon tumbuh bergantian, lalu jeda 3 detik untuk menebak','Dari kode'),
(8.5,'Ibnu Umar duduk, terlihat dari belakang, dengan nama Latin kecil. Di atasnya gelembung pikiran dengan lampu menyala.','Ibnu Umar = anak Umar','[📜] "Di sana ada seorang anak muda, Ibnu Umar. Di dalam hatinya, ia sudah menduga jawabannya."','Senandung pelan','Lampu di gelembung pikiran menyala saat "menduga"','Dari kode'),
(11.5,'Abu Bakar dan Umar duduk di depan, Ibnu Umar yang lebih kecil di belakang mereka. Semuanya dari belakang. Balon ucapan mereka kosong. Cahaya tetap hangat, tidak suram.','Tidak ada, cukup subtitle','[📜] "Tetapi ia diam. Ia yang paling muda di situ, dan ia melihat Abu Bakar dan Umar pun diam. Ia malu."','Hening sejenak di akhir','Gelembung pikiran mengecil dan tersimpan di samping Ibnu Umar','Dari kode'),
(7.5,'Para sahabat dari belakang, dengan balon ucapan. Awan di depan pohon rahasia mulai bergerak. Balon menggantikan subtitle.','"Beritahukanlah kepada kami, pohon apakah itu, wahai Rasulullah?"','[📜] "Para sahabat berkata, \'Beritahukanlah kepada kami, pohon apakah itu, wahai Rasulullah?\'"','Senandung naik sedikit','Balon muncul, awan bersiap terbuka','Dari kode'),
(8,'Awan terbuka. Pohon kurma yang hijau dan berbuah tampak utuh. Jeda 2,5 detik tanpa VO.','**Pohon kurma!**','[📜] "Nabi ﷺ menjawab, \'Itu adalah pohon kurma.\'"','Senandung kembali','Awan tersibak, pelepah mekar, buah muncul','Dari kode'),
(13.5,'Senja di dekat pohon kurma. Ibnu Umar dan Umar duduk berdampingan memandang matahari terbenam, dari belakang.','Ini dan itu = barang-barang yang disukai orang','[📜] "Ibnu Umar lalu bercerita kepada ayahnya, Umar. Kata Umar, seandainya tadi anaknya mengucapkan jawaban itu, hal itu lebih ia sukai daripada memiliki ini dan itu."','Senandung lembut','Ibnu Umar duduk di samping ayahnya, kepala Umar sedikit menoleh kepadanya','Dari kode'),
(11,'Pohon kurma di tengah. Manfaatnya muncul satu per satu: buah, keranjang anyaman, rumah, dan daun yang tetap hijau.','Penjelasan ulama','[💬] "Kenapa mirip pohon kurma? Kata para ulama, pohon kurma banyak manfaatnya. Seorang muslim juga berusaha bermanfaat untuk orang lain."','Senandung lembut','Manfaat muncul bergantian di sekeliling pohon','Dari kode'),
(14.5,'**Masa kini:** transisi ke warna kelas yang hangat. Anak-anak dilihat dari belakang. Seorang anak ragu, lalu mengangkat tangan.','Tidak ada, cukup subtitle','[💬] "Sekarang, kita. Pernah malu menjawab di kelas? Itu wajar. Kalau kamu tahu, angkat tangan dan bicara dengan sopan, ya. Kalau belum tepat, tidak apa-apa."','Suara kelas samar','Tangan naik pelan, kamera mendekat','Ruang kelas kosong (bisa dari kode)'),
(7,'Kartu penutup di dekat pohon kurma saat matahari terbenam.','Aku boleh malu, tapi aku tetap berani mencoba. · HR. Bukhari 61, 62, 72, 131 · Muslim 2811 · *Satu Kisah, Satu Kebaikan*','[💬] "Aku boleh malu, tapi aku tetap berani mencoba."','Senandung selesai','Pelepah kurma bergoyang pelan','Dari kode')]
mm=lambda x:'%d:%02d'%divmod(int(x+.5),60)
TOT=sum(n[0] for n in N);t=0;tab=''
bersih=lambda s:re.sub(r'\[.*?\]\s*','',s)
for i,(d,v,k,vo,au,*_) in enumerate(N,1):
    w=len(re.findall(r"[\w'-]+",bersih(vo).replace('ﷺ','a b c d')));assert w/1.95<=d-.3,(i,w/1.95,d)
    tab+=f'| {i} | {mm(t)}–{mm(t+d)} | {v} | {k} | {vo} | {au} |\n';t+=d
KATA=sum(len(re.findall(r"[\w'-]+",bersih(n[3]))) for n in N);KAR=sum(len(bersih(n[3])) for n in N)
open(D+'naskah.md','w').write(f'''# Naskah Video: Teka-teki Pohon yang Mirip Muslim

**Status: usulan, menunggu persetujuan founder.**
**Format:** 9:16 vertikal · **Durasi:** ±{TOT:.0f} detik (perkiraan dari tempo suara Aya di video Zamzam) · **VO:** {KATA} kata, ±{KAR} karakter
**Suara:** Aya, sama dengan video Air Zamzam
**Sumber:** `Islamic-parenting-stories/06-stories/P5-S04-teka-teki-pohon-kurma/short-video.md` versi 0.2.1, `read-aloud.md`, dan `research.md`. Dokumen sumber belum diubah.
**Aturan:** `illustration-guidelines.md`, `short-video-guidelines.md`, `audio-guidelines.md`, `child-safety-guidelines.md`

Penanda (tidak dibacakan): [📜] fakta riwayat · [💬] narasi penjelas

| # | Waktu | Visual | Teks layar | Narasi VO | Audio |
|---|---|---|---|---|---|
{tab}
## Yang berubah dari naskah lama

| Perubahan | Alasan |
|---|---|
| Penjelasan **kenapa pohon kurma mirip muslim** masuk ke video (adegan 10) | Dulu hanya ada di caption, jadi teka-tekinya tidak pernah terjawab utuh. Diberi label "Penjelasan ulama". |
| Sahabat digambar dari belakang tanpa wajah, bukan sebagai tunas dan pohon kurma | Keputusan founder, dicatat di `illustration-guidelines.md`. Perlu ditanyakan ke peninjau agama. Lingkaran nama Arab hanya untuk Nabi Muhammad ﷺ. |
| Ada jeda untuk menebak (adegan 4) dan jeda saat jawaban terbuka (adegan 8) | Anak ikut bermain, dan klimaksnya terasa. |
| Pertanyaan para sahabat dimuat utuh (adegan 7) | Kutipannya ada di `read-aloud.md`, dan mengantar ke jawaban. |
| "Sahabat", "Ibnu Umar", dan "ini dan itu" dijelaskan di layar | Istilahnya asing bagi anak 6–8 tahun. |
| "Kalau belum tepat, tidak apa-apa" (adegan 11) | Anak tidak takut salah. Maknanya dari `read-aloud.md`. |
| "Sekarang, kita" membuka adegan masa kini | Diminta di `illustration-guidelines.md`. |

## Batas yang dijaga

- Alasan Ibnu Umar diam hanya yang disebut riwayat: paling muda, Abu Bakar dan Umar diam, dan malu. Adegan 6 tidak dibuat sedih atau suram.
- Malu tidak dicela.
- Nama pohon yang ditebak para sahabat tidak disebut, karena riwayat tidak merincinya.
- Ucapan Umar tetap kalimat tidak langsung, sesuai HR. Bukhari no. 131.
- Tidak ada sosok atau siluet Nabi ﷺ. Para sahabat hanya terlihat dari belakang, tanpa wajah dan tanpa raut.
''')
# ---------- gambar ----------
def kebun(s=1.1,x=-50,y=-40,tint='url(#sky)',f='saturate(1.4) brightness(1.12) contrast(.94)'): return val(B,s,x,y,f,tint)
def lengkung(x,y,a,L,w,c):
    a=math.radians(a);dx,dy=math.cos(a),math.sin(a);ex,ey=x+dx*L,y+dy*L+L*.5;mx,my=x+dx*L*.55,y+dy*L*.75-L*.12;nx,ny=-dy*w,dx*w
    return path(f'M{x:.0f},{y:.0f} Q{mx+nx:.0f},{my+ny-w*.7:.0f} {ex:.0f},{ey:.0f} Q{mx-nx*.4:.0f},{my-ny*.4+w*.9:.0f} {x:.0f},{y:.0f} Z',c)
def kurma(x,y,s=1,buah=1,c=(HJ_,HJT,HJL),tr=('#A9713F','#7F5029')):
    h=560;g=el(0,4,120,18,INK,.25)+path(f'M-44,0 Q-20,{-h*.5} -26,{-h} L26,{-h} Q22,{-h*.5} 46,0 Z',tr[0])+path(f'M10,0 Q12,{-h*.5} 8,{-h} L26,{-h} Q22,{-h*.5} 46,0 Z',tr[1])
    g+=''.join(path(f'M{-38+i*1.6:.0f},{-40-i*62} Q0,{-18-i*62} {40-i*2},{-40-i*62} L{38-i*2},{-54-i*62} Q0,{-32-i*62} {-36+i*1.6:.0f},{-54-i*62} Z',tr[1],.55) for i in range(8))
    back=[(-160,300),(-20,300),(-115,270),(-65,270)];fr=[(-178,290),(-2,290),(-140,310),(-40,310),(-90,250),(168,220),(12,220)]
    g+=''.join(lengkung(0,-h,a,L,34,c[1]) for a,L in back)+''.join(lengkung(0,-h,a,L,36,c[0] if i%2 else c[2]) for i,(a,L) in enumerate(fr))
    if buah: g+=''.join(path(f'M0,{-h+6} Q{k*40},{-h+20} {k*62},{-h+62} L{k*56},{-h+66} Q{k*34},{-h+30} -4,{-h+14} Z','#D9A24A')+''.join(el(k*62+dx,-h+74+dy,15,20,cc) for dx,dy,cc in [(-16,0,'#8A3F1E'),(14,4,'#A5522A'),(-4,24,'#6E3219'),(20,32,'#8A3F1E'),(-20,36,'#A5522A'),(2,52,'#8A3F1E')]) for k in(-1,1))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
def pohon(x,y,s,j):
    T='#8A5B34'
    if j=='payung': g=path('M-16,0 Q-10,-150 -70,-250 L-54,-256 Q0,-190 4,-150 Q20,-200 66,-256 L80,-246 Q20,-140 18,0 Z',T)+path('M-190,-250 Q-170,-340 -40,-340 Q30,-380 110,-330 Q190,-320 190,-250 Q0,-218 -190,-250 Z','#8FA857')+path('M-190,-250 Q0,-300 190,-250 Q0,-218 -190,-250 Z','#6E8A43')
    elif j=='bulat': g=path('M-18,0 L-10,-160 H12 L20,0 Z',T)+el(-60,-210,88,78,'#A3B56A')+el(62,-214,90,80,'#869C50')+el(0,-272,98,84,'#A3B56A')+el(34,-250,60,48,'#869C50')
    elif j=='semak': g=el(-70,-60,84,64,'#B7A662')+el(72,-58,84,62,'#988A49')+el(0,-96,92,78,'#B7A662')+el(26,-80,56,44,'#988A49')
    else: g=path('M-14,0 L-8,-120 H10 L16,0 Z',T)+path('M0,-400 Q96,-250 78,-130 Q0,-96 -78,-130 Q-96,-250 0,-400 Z','#7F9F63')+path('M0,-400 Q96,-250 78,-130 Q50,-112 14,-112 Q50,-250 0,-400 Z','#62824A')
    return f'<g transform="translate({x} {y}) scale({s})">{el(0,4,110,16,INK,.22)}{g}</g>'
daun=lambda x,y,r,c,s=1:f'<g transform="translate({x} {y}) rotate({r}) scale({s})">'+path('M-34,0 Q0,-26 34,0 Q0,26 -34,0 Z',c)+path('M-34,0 Q0,6 34,0 Q0,26 -34,0 Z',INK,.12)+'</g>'
def gugur(x,y,s):
    r=random.Random(6);return f'<g transform="translate({x} {y}) scale({s})">{el(0,4,110,16,INK,.22)}'+path('M-18,0 Q-8,-190 -90,-300 L-72,-308 Q-6,-240 0,-200 Q14,-260 84,-330 L96,-318 Q26,-210 22,0 Z','#8A5B34')+''.join(daun(r.randint(-150,150),r.randint(-420,-250),r.randint(0,180),r.choice(['#E7B23F','#D98A34','#F0C75E']),1.25) for _ in range(34))+'</g>'
jatuh=lambda seed,x0,x1,y0,y1,n,cs:''.join((lambda r:''.join(daun(r.randint(x0,x1),r.randint(y0,y1),r.randint(0,180),r.choice(cs),.9) for _ in range(n)))(random.Random(seed)))
rahasia=lambda x,y,s:kurma(x,y,s,0,('#48705A','#3A5E4B','#557E67'),('#6E5A45','#5C4A38'))+cloud(x-20*s,y-640*s,1.7*s,'#FFFDF6',1)+cloud(x+130*s,y-500*s,1.6*s,'#FFFDF6',1)+cloud(x-130*s,y-470*s,1.6*s,'#FFFDF6',1)+cloud(x,y-350*s,1.75*s,'#FFFDF6',1)+f'<text class="t" x="{x+10}" y="{y-430*s}" font-size="{230*s}" fill="{HJT}" text-anchor="middle">?</text>'
tetes=lambda x,y,s=1:''
sepatu=lambda *a:''
exec(open(SP+'tokoh.py').read())
IUM=lambda x,y,s,m=0:belakang(x,y,s,'#3E9B5B','#2C7345',duduk=1,peci=('#FFF8E8','#E2CFA6'),miring=m)
NM=lambda x,y,r=130:med('محمد ﷺ','Nabi Muhammad ﷺ',x,y,r,TEAL)
SH=lambda x,y,r=110:med('الصحابة','Para sahabat',x,y,r,'#A67C3D')
IU=lambda x,y,r=100:med('ابن عمر','Ibnu Umar',x,y,r,HJ_)
UM=lambda x,y,r=130:med('عمر','Umar',x,y,r,BIRU)
AB=lambda x,y,r=130:med('أبو بكر','Abu Bakar',x,y,r,UNGU)
tanah=lambda y=1560,c='#E3BC7C',d='#CFA361':path(f'M0,{y} Q270,{y-50} 560,{y-10} T1080,{y-30} V1920 H0 Z',c)+path(f'M0,{y+190} Q330,{y+130} 640,{y+180} T1080,{y+150} V1920 H0 Z',d)
def kartu(ls,y,label,ket=None):
    h=len(ls)*64+(150 if ket else 110);return f'<rect x="100" y="{y}" width="880" height="{h}" rx="56" fill="{CREAM}"/><text class="s" x="540" y="{y+62}" font-size="42" fill="{HJT}" text-anchor="middle">{label}</text>'+''.join(f'<text class="s" x="540" y="{y+132+i*64}" font-size="50" fill="{INK}" text-anchor="middle">{l}</text>' for i,l in enumerate(ls))+(f'<text class="s" x="540" y="{y+h-34}" font-size="40" fill="{HJT}" text-anchor="middle">{ket}</text>' if ket else '')
def pikir(x,y,isi,r=96): return el(x,y,r*1.25,r,CREAM)+el(x-r*.8,y+r*.3,r*.6,r*.55,CREAM)+el(x+r*.8,y+r*.25,r*.65,r*.6,CREAM)+el(x-r*.5,y+r*1.28,20,17,CREAM)+el(x-r*.72,y+r*1.62,12,10,CREAM)+isi
lampu=lambda x,y,s=1:f'<g transform="translate({x} {y}) scale({s})">'+el(0,-6,74,74,'#FFE08A',.45)+path('M-40,-14 Q-42,-62 0,-64 Q42,-62 40,-14 Q36,10 20,24 V36 H-20 V24 Q-36,10 -40,-14 Z','#FFC94D')+path('M-18,40 H18 V54 Q0,66 -18,54 Z','#8A7A63')+'</g>'
pilk=lambda ls,y,w=900:f'<rect x="{540-w/2}" y="{y}" width="{w}" height="{30+len(ls)*54}" rx="{min(50,(30+len(ls)*54)/2)}" fill="{CREAM}" opacity=".95"/>'+''.join(f'<text class="s" x="540" y="{y+56+i*54}" font-size="44" fill="{INK}" text-anchor="middle">{l}</text>' for i,l in enumerate(ls))
P={}
P[1]=kebun()+sun(220,300,78)+cloud(780,290,.8)+tanah()+rahasia(560,1640,1.35)+''.join(star(*z) for z in [(150,760,20,'#FFF3CF'),(960,700,24,'#FFF3CF'),(180,1300,16,'#FFF3CF'),(930,1330,18,'#FFF3CF')])+cap(['Pohon apa yang mirip','orang muslim?'],480,64)
P[2]=kebun()+sun(880,270,74)+cloud(210,290,.9)+tanah(1500)+NM(540,660,160)+pilk(['Sahabat: orang beriman yang','belajar langsung dari Nabi ﷺ'],960)+kelompok(540,1700,1.12)
P[3]=kebun()+cloud(230,260,.7)+cloud(850,330,.6)+tanah(1600)+gugur(270,1660,1.2)+jatuh(8,90,480,1330,1780,9,['#E7B23F','#D98A34','#F0C75E'])+rahasia(780,1680,.92)+kartu(['“Di antara pepohonan, ada satu','pohon yang daunnya tidak gugur, …','pohon apakah itu?”'],440,'Nabi ﷺ bertanya')
tq=lambda x,y:el(x,y,46,46,CREAM)+f'<text class="t" x="{x}" y="{y+24}" font-size="70" fill="{HJT}" text-anchor="middle">?</text>'
P[4]=kebun()+sun(840,290,80)+cloud(250,320,.85)+tanah(1380)+pohon(260,1330,1.05,'payung')+pohon(800,1370,.95,'runcing')+pohon(300,1690,.85,'semak')+pohon(840,1780,.95,'bulat')+tq(260,920)+tq(800,930)+tq(300,1500)+tq(840,1410)+cap(['Kalau kamu, tebak apa?'],700,62)
P[5]=kebun()+sun(220,300,78)+cloud(820,330,.8)+tanah(1500)+IUM(470,1640,1.5)+pikir(740,840,lampu(740,835,1.15),132)+pilk(['Ibnu Umar = anak Umar'],1700,640)
P[6]=kebun()+cloud(230,300,.8)+cloud(840,380,.6)+sun(560,260,64)+tanah(1420)+belakang(290,1360,1.12,'#83577C','#68425F',SB[0],1)+belakang(790,1360,1.12,'#3F6590','#2E4E72',SB[1],1)+''.join(f'<rect x="{x-80}" y="640" width="160" height="90" rx="44" fill="{CREAM}"/>'+path(f'M{x-18},722 L{x+4},756 L{x+22},722 Z',CREAM)+''.join(el(x-34+i*34,685,9,9,'#B5A78C') for i in range(3)) for x in (290,790))+nama_(290,1425,'Abu Bakar')+nama_(790,1425,'Umar')+IUM(540,1760,.82)+pikir(745,1545,lampu(745,1543,.5),56)+nama_(540,1815,'Ibnu Umar')
P[7]=kebun()+cloud(240,270,.7)+tanah(1600)+rahasia(700,1440,.92)+balon(90,440,800,['“Beritahukanlah kepada kami,','pohon apakah itu, wahai','Rasulullah?”'],(260,230),54)+kelompok(400,1790,.92)
P[8]=kebun(1.1,-50,-40,'url(#sky)','saturate(1.5) brightness(1.15) contrast(.94)')+sun(860,300,92)+tanah()+cloud(60,700,1.1)+cloud(1040,860,1.1)+kurma(540,1700,1.45)+''.join(star(*z) for z in [(180,560,26,'#FFF3CF'),(900,600,22,'#FFF3CF'),(300,1180,18,'#FFF3CF'),(830,1220,20,'#FFF3CF')])+cap(['Pohon kurma!'],440,96,HJT)
P[9]=kebun(1.1,-50,-40,'url(#jingga)','saturate(1.3) brightness(1.04)')+sun(640,700,130)+cloud(260,320,.8,'#FFE7C9')+tanah(1560,'#D89A5E','#BF7F47')+kurma(930,1640,.85)+belakang(480,1640,1.2,'#3F6590','#2E4E72',SB[1],1,miring=-7)+IUM(190,1660,.9)+nama_(480,1350,'')+f'<rect x="90" y="420" width="900" height="130" rx="50" fill="{CREAM}" opacity=".95"/>'+nama_(190,1715,'Ibnu Umar')+nama_(480,1715,'Umar')+''.join(f'<text class="s" x="540" y="{475+i*52}" font-size="42" fill="{INK}" text-anchor="middle">{l}</text>' for i,l in enumerate(['Ini dan itu: barang-barang','yang disukai orang']))
def ikon(x,y,isi): return el(x,y+6,112,112,INK,.16)+el(x,y,112,112,CREAM)+f'<g transform="translate({x} {y})">{isi}</g>'
buah=''.join(el(a,b,24,34,c,1,r)+el(a-8,b-10,6,10,'#D08A5A',.9,r) for a,b,r,c in [(-38,12,-18,'#8A3F1E'),(2,-16,6,'#A5522A'),(40,16,20,'#6E3219'),(4,42,0,'#8A3F1E')])
krj=path('M-66,-14 H66 L50,58 Q0,74 -50,58 Z','#D9A24A')+''.join(f'<path d="M{-60+i*4},{4+i*18} H{60-i*4}" stroke="#A8742C" stroke-width="7"/>' for i in range(3))+''.join(f'<path d="M{-40+i*26},-12 L{-32+i*21},62" stroke="#A8742C" stroke-width="6"/>' for i in range(4))+'<path d="M-46,-16 Q0,-92 46,-16" fill="none" stroke="#A8742C" stroke-width="11"/>'
rmh=path('M-58,60 V-6 H58 V60 Z','#E0B47C')+path('M-78,-2 L0,-70 L78,-2 Z','#A9713F')+path('M-16,60 V18 Q0,2 16,18 V60 Z','#7F5029')
tdh='<g transform="rotate(-38)">'+path('M-82,0 Q0,-62 82,0 Q0,62 -82,0 Z',HJ_)+path('M-82,0 Q0,10 82,0 Q0,62 -82,0 Z',HJT)+path('M-96,-4 H70 V4 H-96 Z',HJL)+'</g>'
P[10]=kebun()+cloud(220,290,.8)+sun(860,290,74)+tanah()+kurma(540,1660,1.2)+ikon(200,860,buah)+ikon(880,860,krj)+ikon(200,1260,rmh)+ikon(880,1260,tdh)+f'<rect x="330" y="470" width="420" height="78" rx="39" fill="{HJT}"/><text class="s" x="540" y="524" font-size="44" fill="{CREAM}" text-anchor="middle">Penjelasan ulama</text>'
def anak(x,y,s,baju,gelap,rb='#2B1B14',angkat=0,jilbab=None,kulit='#B98058'):
    g=''
    if angkat: g+=path('M96,-330 Q176,-400 150,-600 L196,-606 Q232,-400 140,-270 Z',gelap)+el(172,-630,30,38,kulit,1,-6)
    g+=path('M-150,0 Q-160,-330 -80,-392 Q0,-432 82,-392 Q160,-330 150,0 Z',baju)+path('M54,-404 Q160,-340 150,0 L86,0 Q116,-240 54,-404 Z',gelap)
    if jilbab: g+=path('M-112,-470 Q-118,-628 0,-636 Q118,-628 112,-470 Q150,-380 128,-300 Q0,-250 -128,-300 Q-150,-380 -112,-470 Z',jilbab[0])+path('M60,-618 Q118,-590 112,-470 Q150,-380 128,-300 Q100,-286 66,-280 Q104,-440 60,-618 Z',jilbab[1])
    else: g+=el(0,-500,98,108,kulit)+path('M-102,-484 Q-118,-624 0,-630 Q118,-624 102,-484 Q82,-410 0,-406 Q-82,-410 -102,-484 Z',rb)
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
exec(open(SP+'hewan.py').read())
P[11]=('<rect width="1080" height="1920" fill="#F2C98F"/><rect y="1260" width="1080" height="660" fill="#B9773F"/><rect x="130" y="560" width="820" height="500" rx="26" fill="#8A5230"/><rect x="156" y="586" width="768" height="448" rx="14" fill="#2F6B5A"/>'
 +'<g fill="none" stroke="#F2C879" stroke-width="8" stroke-linecap="round"><path d="M760,900 l14,30 33,4 -24,23 6,33 -29,-16 -29,16 6,-33 -24,-23 33,-4 Z"/></g><g fill="none" stroke="#E9F2E4" stroke-width="8" stroke-linecap="round" opacity=".9"><path d="M250,700 h90 M295,655 v90 M400,700 h70 M530,680 h80 M530,722 h80"/><path d="M720,760 v-60 q50,-50 100,0 v60 Z"/></g><text class="t" x="330" y="930" font-size="96" fill="#E9F2E4" opacity=".9">2 + 3 = ?</text>'
 +'<rect x="150" y="1052" width="780" height="26" rx="10" fill="#6E3F22"/>'
 +''.join(poly(f'{x},{330+d} {x+92},{330+d2} {x+50},{430+d}',c) for x,d,d2,c in [(40,0,14,'#E77F5B'),(170,18,28,HJ_),(300,32,38,'#FFF3D6'),(430,40,42,'#E0A030'),(560,42,38,'#E77F5B'),(690,38,28,HJ_),(820,28,14,'#FFF3D6'),(950,12,0,'#E0A030')])+'<path d="M0,324 Q540,410 1080,320" stroke="#8A4F33" stroke-width="7" fill="none"/>'
 +anak(190,1480,.62,'#D9825A','#B8643F')+anak(905,1490,.62,'#7FA8B8','#5F8798',jilbab=('#F4E6CC','#DCC7A2'))
 +f'<rect x="40" y="1440" width="300" height="34" rx="14" fill="#8A4F2B"/><rect x="755" y="1450" width="300" height="34" rx="14" fill="#8A4F2B"/>'
 +anak(540,1860,1.0,'#2F6F73','#235457',angkat=1)+'<rect x="230" y="1790" width="640" height="130" fill="#8A4F2B"/><rect x="200" y="1760" width="700" height="46" rx="20" fill="#A7643A"/>')
P[12]=kebun(1.1,-50,-40,'url(#jingga)','saturate(1.3) brightness(1.04)')+sun(250,1180,120)+cloud(240,290,.8,'#FFE7C9')+cloud(850,380,.6,'#FFE7C9')+tanah(1560,'#D89A5E','#BF7F47')+kurma(800,1650,.8)+f'<rect x="110" y="520" width="860" height="440" rx="64" fill="{CREAM}" opacity=".96"/>'+cap(['Aku boleh malu,',f'<tspan fill="{HJT}">tapi aku tetap</tspan>',f'<tspan fill="{HJT}">berani mencoba.</tspan>'],625,66)+f'<text class="s" x="540" y="862" font-size="38" fill="#56605E" text-anchor="middle">HR. Bukhari 61, 62, 72, 131 · Muslim 2811</text><text class="t" x="540" y="926" font-size="48" fill="{BR}" text-anchor="middle">Satu Kisah, Satu Kebaikan</text>'
# ---------- halaman ----------
E='';t=0
for i,(d,v,k,vo,au,gr,gb) in enumerate(N,1):
    E+=f'<article><div class="f"><svg viewBox="0 0 1080 1920" role="img" aria-label="Sketsa adegan {i}">{P[i]}<rect width="1080" height="1920" filter="url(#g)" opacity=".16" style="mix-blend-mode:multiply"/></svg></div><h2><b>{i}</b><span>{mm(t)}–{mm(t+d)}</span></h2><p>{html.escape(bersih(vo).strip(chr(34)),quote=False)}</p><p class="m">Gerak: {gr}.</p></article>';t+=d
exec(b3[b3.index("tail=src[src.index("):b3.index("exec(tail)")].replace("src[src.index","open(SP+'board2.py').read()[open(SP+'board2.py').read().index"))
H=tail[tail.index("H=f'''"):tail.rindex("open(D+")]
H=H.replace('Storyboard 3: Air Zamzam','Storyboard: Teka-teki Pohon yang Mirip Muslim').replace('<title>Storyboard Air Zamzam','<title>Storyboard Pohon Kurma')
H=re.sub(r'<p>Satu Kisah, Satu Kebaikan\..*?</p></header>',f'<p>Satu Kisah, Satu Kebaikan. 12 adegan, ±{TOT:.0f} detik, 9:16. Gayanya sama dengan video Air Zamzam, dengan hijau kurma sebagai warna utama. Subtitle belum digambar. Semua benda masih sketsa dari kode.</p></header>',H)
H=H.replace('<linearGradient id="dusk"','<linearGradient id="jingga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2A27A"/><stop offset=".5" stop-color="#FFD09A"/><stop offset="1" stop-color="#E7A873"/></linearGradient><linearGradient id="dusk"')
exec(H);assert H.count('<article')==12
open(D+'storyboard.html','w').write(H)
print('total',TOT,'kata',KATA,'karakter',KAR)
