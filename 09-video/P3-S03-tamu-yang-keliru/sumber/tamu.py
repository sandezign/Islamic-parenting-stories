import pathlib;AKAR=str(next(p for p in pathlib.Path(__file__).resolve().parents if p.name=='09-video'))+'/';SP=AKAR+'_bersama/'
import re,math,random,html
D=AKAR+'P3-S03-tamu-yang-keliru/'
# ---------- naskah ----------
N=[ # durasi, visual, teks layar, VO, audio, gerak
(7,'**Masa kini:** lantai ruang keluarga. Gelas terguling dan susu tumpah, kucing menengok dari samping.','Apa yang ingin kamu lakukan?','[💬] "Adikmu menumpahkan susu di lantai. Apa yang pertama kali ingin kamu lakukan?"','Suara rumah pelan','Susu melebar pelan di lantai, ekor kucing bergoyang'),
(9,'Bagian dalam masjid yang polos, tanpa detail tempat. Lingkaran nama Nabi Muhammad ﷺ di atas. Para sahabat berkumpul, terlihat dari belakang.','Sahabat: orang beriman yang belajar langsung dari Nabi ﷺ','[📜] "Suatu ketika, para sahabat sedang berada di masjid bersama Rasulullah ﷺ."','Suasana ruangan tenang','Warna masa kini berganti menjadi warna kisah, lalu lingkaran nama menyala saat "Rasulullah" disebut'),
(10,'Seorang lelaki, terlihat dari belakang, melangkah di tengah ruangan ke arah satu sisi masjid, lengannya terayun. Adegan berhenti sebelum ia sampai. Buang air tidak digambar.','Badui: orang Arab yang tinggal di padang pasir','[📜] "Lalu datanglah seorang Badui. Lelaki itu menuju salah satu sisi masjid. Lalu, ia buang air kecil di sana."','Langkah kaki pelan, berhenti sebelum kalimat terakhir. Kalimat terakhir tanpa bunyi pengiring','Lelaki melangkah pelan. Sebelum kalimat "Lalu, ia buang air kecil di sana", layar sudah berpindah ke lengkung masjid yang kosong'),
(6.5,'Para sahabat berdiri, terlihat dari belakang. Balon ucapan di atas mereka. Lelaki Badui tidak ada di adegan ini.','"Berhenti! Berhenti!"','[📜] "Orang-orang bangkit ke arahnya. Para sahabat berkata, \'Berhenti! Berhenti!\'"','Hening sejenak di akhir','Para sahabat bangkit satu per satu dengan subtitle kalimat pertama, lalu balon muncul'),
(9,'Lengkung masjid yang tenang dengan tanda tanya di dalam gelembung pikiran. Tanpa tokoh. Jeda 2 detik untuk menebak.','Coba tebak!','[💬] "Sekarang coba tebak. Apa yang akan dilakukan Nabi ﷺ?"','Senandung vokal pelan mulai','Tanda tanya mengembang dan mengempis pelan'),
(8.5,'Lingkaran nama Nabi Muhammad ﷺ dengan balon ucapan. Para sahabat berdiri menghadapnya, terlihat dari belakang.','"Jangan hentikan dia di tengah-tengah. Biarkan dia."','[📜] "Rasulullah ﷺ bersabda, \'Jangan hentikan dia di tengah-tengah. Biarkan dia.\'"','Senandung berhenti selama sabda','Lingkaran nama menyala, lalu balon muncul'),
(13.5,'Lingkaran nama dan balon ucapan. Para sahabat tetap di tempatnya, terlihat dari belakang.','"Sesungguhnya kalian diutus untuk memudahkan, dan tidak diutus untuk menyulitkan." · Diutus = diberi tugas','[📜] "Beliau juga bersabda kepada mereka, \'Sesungguhnya kalian diutus untuk memudahkan, dan tidak diutus untuk menyulitkan.\' Para sahabat pun membiarkan lelaki itu sampai selesai."','Hening selama sabda, lalu senandung pelan','Balon muncul dalam dua bagian. Setelah balon hilang, arti "diutus" muncul. Para sahabat diam di tempat'),
(14.5,'Lingkaran nama di atas. Lelaki Badui berdiri menghadapnya, terlihat dari belakang.','Masjid tidak pantas untuk kotoran','[📜] "Rasulullah ﷺ memanggil lelaki itu. Beliau menjelaskan bahwa masjid tidak pantas untuk kotoran." [💬] "Sepertinya, lelaki Badui itu belum tahu aturan di masjid."','Senandung pelan','Lelaki melangkah mendekat, lingkaran nama menyala'),
(8,'Latar polos, bukan di dalam masjid. Tiga kartu ikon: hati, sajadah, dan mushaf. Ikon hanya lambang, bukan benda di kisah.','Masjid itu hanyalah untuk… · Mengingat Allah · Salat · Membaca Al-Qur\'an','[📜] "Beliau bersabda, \'Masjid itu hanyalah untuk mengingat Allah, salat, dan membaca Al-Qur\'an.\'"','Hening selama sabda','Ikon muncul satu per satu saat disebut'),
(11,'Seorang lelaki lain, terlihat dari belakang, menuangkan air dari timba ke lantai. Lingkaran nama tidak ada di adegan ini.','Tidak ada, cukup subtitle','[📜] "Kemudian beliau menyuruh seorang lelaki di sana. Lelaki itu membawa setimba air, lalu menyiramkannya ke tempat yang tadi terkena."','Air dituang','Air mengalir dari timba, lantai menjadi bersih'),
(12.5,'**Masa kini:** kembali ke ruang keluarga. Kakak dan adik, terlihat dari belakang, mengelap susu bersama.','1 Tarik napas · 2 Beri tahu dengan lembut · 3 Bereskan bersama','[💬] "Sekarang, kita. Kalau adik atau teman keliru, yuk, tarik napas dulu, beri tahu dengan lembut, lalu bereskan bersama. Kamu juga boleh keliru, Nak."','Suara rumah, senandung hangat','Kain lap bergerak, tumpahan mengecil'),
(6.5,'Kartu penutup di dalam masjid yang polos, timba air di bawah kartu.','Yang belum tahu, kita beri tahu dengan lembut. · HR. Bukhari 220, 6025, 6128 · Muslim 284, 285 · *Satu Kisah, Satu Kebaikan*','[💬] "Yang belum tahu, kita beri tahu dengan lembut."','Senandung selesai','Permukaan air di timba beriak pelan')]
mm=lambda x:'%d:%02d'%divmod(int(x+.5),60);bersih=lambda s:re.sub(r'\[.*?\]\s*','',s)
TOT=sum(n[0] for n in N);t=0;tab=''
for i,(d,v,k,vo,au,_) in enumerate(N,1):
    w=len(re.findall(r"\w[\w'-]*",bersih(vo).replace('ﷺ','a b c d')));assert w/1.95<=d-.3,(i,w/1.95,d)
    tab+=f'| {i} | {mm(t)}–{mm(t+d)} | {v} | {k} | {vo} | {au} |\n';t+=d
KATA=sum(len(re.findall(r"\w[\w'-]*",bersih(n[3]))) for n in N);KAR=sum(len(bersih(n[3])) for n in N)
open(D+'naskah.md','w').write(f'''# Naskah Video: Tamu yang Keliru di Masjid

**Status: usulan, menunggu persetujuan founder.**
**Format:** 9:16 vertikal · **Durasi:** ±{TOT:.0f} detik (perkiraan dari tempo suara Aya di video Zamzam) · **VO:** {KATA} kata, ±{KAR} karakter
**Suara:** Aya, sama dengan video Air Zamzam
**Sumber:** `06-stories/P3-S03-tamu-yang-keliru/read-aloud.md` versi 0.1.0 dan `research.md`. `short-video.md` belum ada dan diisi setelah naskah ini disetujui.
**Aturan:** `illustration-guidelines.md`, `short-video-guidelines.md`, `audio-guidelines.md`, `child-safety-guidelines.md`

Penanda (tidak dibacakan): [📜] fakta riwayat · [💬] narasi penjelas

| # | Waktu | Visual | Teks layar | Narasi VO | Audio |
|---|---|---|---|---|---|
{tab}
## Cek kesesuaian dengan riwayat

| Yang dipangkas atau diubah | Kenapa maknanya tidak bergeser |
|---|---|
| Semua kalimat [📜] diambil dari `read-aloud.md` | Tidak ada kutipan atau fakta baru. |
| Sabda tentang masjid dipersingkat, tanpa kata "kencing" | Sama dengan `read-aloud.md`. Pemangkasannya dicatat di sana. |
| Reaksi yang lebih keras di Bukhari 6128 tidak disebut | Untuk usia 6–8 tahun. Dicatat di `read-aloud.md`. |
| Dua jalur riwayat digabung: Anas (adegan 2–4, 6, 8–10) dan Abu Hurairah (adegan 7, sabda "memudahkan"). Kalimat terakhir adegan 7 dari Anas | Dicatat di `research.md`. Setiap sabda memakai rujukannya sendiri. |
| "Lembut bukan berarti yang keliru dibiarkan saja" tidak diucapkan | Terlihat dari tiga langkah di adegan 11 dan siraman air di adegan 10. Tetap ada di `read-aloud.md`. |
| Arti "sahabat" dan "Badui" hanya di teks layar, dan arti "Rasulullah" lewat label lingkaran nama | Supaya video tidak bertambah panjang. Orang tua bisa membacakannya. |

## Batas yang dijaga

- Buang air **tidak digambar dan tidak diberi suara**. Hanya disebut sekali di VO.
- Tidak ada sosok atau siluet Nabi ﷺ. Lingkaran nama tidak ada di adegan 3, 4, dan 10.
- Lelaki Badui digambar dari belakang, tanpa wajah, karena riwayat yang dibaca tidak menegaskan apakah ia sahabat. Lelaki pembawa timba dan para sahabat juga dari belakang.
- Balon ucapan di adegan 4, 6, dan 7 menggantikan subtitle hanya untuk kutipannya. Kalimat lain tetap memakai subtitle.
- Balon, daftar langkah, dan kartu penutup lebih dari 2 baris. Di video, isinya muncul bertahap, paling banyak 2 baris baru sekali tampil. Storyboard menggambar keadaan akhirnya.
- Tidak ada raut, rasa malu, atau rasa marah yang digambar. Para sahabat berdiri biasa, tanpa mengepung dan tanpa mengangkat tangan.
- Masjid digambar polos: tanpa menara, kubah, lantai pasir, atau tanda Masjid Nabawi.
- Ikon di adegan 9 hanya lambang, dengan gaya kartu, supaya tidak dikira benda di masa itu.
- Adegan masa kini (1 dan 11) memakai warna ruang yang berbeda dari masjid. Susu tumpah dipilih agar tidak mengingatkan pada anak yang mengompol.

## Caption (usulan)

Kalau si kecil melihat orang lain keliru, apa yang biasanya ia lakukan? 💧

Kisah ini tentang seorang Badui yang buang air kecil di masjid. Nabi ﷺ meminta para sahabat membiarkannya, dan mereka membiarkannya sampai selesai. Lalu beliau menjelaskan kegunaan masjid dan menyuruh tempat itu disiram.

Coba di rumah: tarik napas, beri tahu dengan lembut, lalu bereskan bersama.

Untuk Ayah dan Ibu: bila si kecil bertanya, jawab singkat. Masjid kita jaga kebersihannya, dan buang air tempatnya di toilet.

Sumber: HR. Bukhari no. 220, 6025, 6128; HR. Muslim no. 284, 285. Kutipan adalah terjemahan makna oleh penyusun.

*Satu Kisah, Satu Kebaikan*

## Durasi

±{TOT:.0f} detik, lebih panjang dari perkiraan outline (60–90 detik) dan mirip dengan Air Zamzam (±117 detik). Bila perlu lebih pendek, adegan 5 (tebakan) dan kalimat "Sepertinya…" di adegan 8 bisa dilepas lebih dulu.

## Perlu diperiksa sebelum terbit

- Teks Muslim 284 dan 285 serta Bukhari 220, 6025, dan 6128 belum dicocokkan dengan sumber kedua.
- Penggambaran sahabat dari belakang masih perlu ditanyakan ke peninjau agama (`illustration-guidelines.md`).
''')
print('total',TOT,'kata',KATA,'karakter',KAR)

# ---------- gambar ----------
NASKAH=(D,N,TOT,KATA,KAR,mm,bersih)
src=open(SP+'board3.py').read();exec(src[:src.index("P={}\n")]);b3=open(SP+'board3.py').read();kp=open(AKAR+'P5-S04-teka-teki-pohon-kurma/sumber/kurma.py').read()
HJ_,HJT,HJL,BIRU,UNGU='#3E9B5B','#2C7345','#7CC48A','#3F6590','#83577C'
exec(kp[kp.index("# ---------- gambar"):kp.index("P={}\n")]);exec(kp[kp.index("def anak("):kp.index("P[11]=(")]);exec(open(SP+'hewan.py').read())
D,N,TOT,KATA,KAR,mm,bersih=NASKAH
# Rambut diteruskan sampai tengkuk, supaya kepala dari belakang tidak terbaca sebagai wajah. Hanya untuk video ini; _bersama/ tidak diubah.
_tk=open(SP+'tokoh.py').read();_a="path(f'M-82,{h+8} Q-70,{h+58} 0,{h+62} Q70,{h+58} 82,{h+8} Z',RB)";assert _tk.count(_a)==1
exec(_tk.replace(_a,"path(f'M-87,{h-4} Q-92,{h+66} -52,{h+92} Q0,{h+112} 52,{h+92} Q92,{h+66} 87,{h-4} Z',RB)"))
pil=lambda ls,y,w=780,c=CREAM,k=INK,sz=44:f'<rect x="{540-w/2}" y="{y}" width="{w}" height="{34+len(ls)*54}" rx="{min(50,(34+len(ls)*54)/2)}" fill="{c}" opacity=".96"/>'+''.join(f'<text class="s" x="540" y="{y+58+i*54}" font-size="{sz}" fill="{k}" text-anchor="middle">{l}</text>' for i,l in enumerate(ls))
def masjid(dx=0,lantai=1240):  # polos: tanpa menara, kubah, dan detail tempat
    o='<rect width="1080" height="1920" fill="#8FC1B8"/><rect width="1080" height="300" fill="#7DB3AA"/><rect y="286" width="1080" height="22" fill="#F3E4C4"/>'
    for x in (-360,0,360,720,1080):
        x+=dx;o+=path(f'M{x+34},{lantai} V760 Q{x+34},560 {x+180},470 Q{x+326},560 {x+326},760 V{lantai} Z','#F3E4C4')+path(f'M{x+66},{lantai} V772 Q{x+66},596 {x+180},520 Q{x+294},596 {x+294},772 V{lantai} Z','url(#teduh)')
    for x in (-360,0,360,720,1080): o+=f'<rect x="{x+dx-34}" y="{lantai-26}" width="68" height="30" rx="8" fill="#DCC596"/><rect x="{x+dx-26}" y="770" width="52" height="{lantai-790}" fill="#E8D5AB"/><rect x="{x+dx+6}" y="770" width="20" height="{lantai-790}" fill="#D3BC8B"/><rect x="{x+dx-36}" y="746" width="72" height="30" rx="8" fill="#DCC596"/>'
    return o+f'<rect y="{lantai}" width="1080" height="{1920-lantai}" fill="#E2C590"/>'+f'<rect y="{lantai}" width="1080" height="16" fill="#C9A86C"/>'+''.join(path(f'M0,{y} H1080 V{y+5} H0 Z','#CFAF76',.7) for y in (lantai+130,lantai+300,lantai+510))
BD=('#A8433A','#7F302B');SBD=('#E9B872','#C08A45')
badui=lambda x,y,s,m=0:belakang(x,y,s,*BD,SBD,miring=m)
def badui_jalan(x,y,s):  # melangkah: lengan terayun, satu kaki terangkat, badan condong
    sepatu_='#7F5029'
    kaki=path('M-72,-40 L-92,22 Q-60,40 -26,22 L-16,-40 Z',sepatu_)+path('M26,-60 L16,-2 Q44,14 74,-2 L78,-60 Z','#6A421F')+el(45,-6,30,14,'#9A6A3C')
    lengan_=garis('M-86,-352 Q-176,-290 -196,-196',BD[0],56)+el(-198,-170,26,25,KUL)+garis('M86,-352 Q160,-300 150,-216',BD[1],56)+el(148,-190,26,25,KULG)
    b=belakang(0,0,1,*BD,SBD);b=b.replace(el(0,4,140,18,INK,.22),'')
    return f'<g transform="translate({x} {y}) scale({s})">{el(-20,24,96,11,INK,.16)}{kaki}<g transform="rotate(7 0 -20)">{lengan_}{b}</g></g>'
def berdiri(x,y,s):
    d=[(-300,-90,.82,0),(0,-120,.82,1),(300,-90,.82,2),(-155,30,.95,3),(160,36,.95,4)]
    return f'<g transform="translate({x} {y}) scale({s})">'+''.join(belakang(a,b,k,*JB[i],SB[i%3]) for a,b,k,i in d)+'</g>'
def timba(x,y,s=1,r=0,air=1):
    g='<path d="M-74,-130 Q0,-250 74,-130" fill="none" stroke="#8A5B34" stroke-width="12"/>'+path('M-84,-134 H84 L62,-8 Q0,12 -62,-8 Z','#B57A45')+path('M30,-134 H84 L62,-8 Q40,1 14,1 Z','#8F5B30')+path('M-79,-104 H79 L76,-84 H-76 Z','#F2C879')+path('M-69,-46 H69 L66,-28 H-66 Z','#F2C879')+el(0,-134,84,20,'#D49A5F')+el(0,-134,70,14,AIR if air else '#6E4524')+(el(-20,-137,22,4,AL) if air else '')
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{g}</g>'
SU='#FFFDF6'
def susu(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})">'+path('M-250,14 Q-280,-34 -170,-46 Q-110,-86 0,-62 Q110,-92 190,-46 Q290,-30 250,18 Q190,62 70,46 Q-40,76 -130,44 Q-220,52 -250,14 Z','#D9C3A2')+path('M-250,4 Q-280,-44 -170,-56 Q-110,-96 0,-72 Q110,-102 190,-56 Q290,-40 250,8 Q190,52 70,36 Q-40,66 -130,34 Q-220,42 -250,4 Z',SU)+el(-60,-30,70,12,'#EFE6D2')+el(310,30,26,12,SU)+el(-300,34,18,9,SU)+'</g>'
gelas=lambda x,y,s=1:f'<g transform="translate({x} {y}) rotate(-82) scale({s})">'+path('M-60,-190 H60 L46,0 Q0,14 -46,0 Z','#BFE3EA',.92)+path('M20,-190 H60 L46,0 Q30,8 8,9 Z','#8CC5D0',.9)+path('M-54,-104 L-46,0 Q0,14 46,0 L54,-104 Q10,-60 -54,-104 Z',SU)+el(0,-190,60,15,'#E4F5F8')+path('M-46,-150 L-38,-40','none')+'</g>'
def ruang():  # masa kini
    o='<rect width="1080" height="1920" fill="#F7C68A"/><rect y="1040" width="1080" height="880" fill="#C98750"/>'+''.join(f'<rect y="{y}" width="1080" height="6" fill="#B07240" opacity=".6"/>' for y in (1130,1260,1430,1640))+'<rect y="1024" width="1080" height="30" fill="#FFF3D6"/>'
    o+='<rect x="620" y="560" width="300" height="290" rx="34" fill="#FFF3D6"/><rect x="644" y="584" width="252" height="242" rx="20" fill="#BFE3EA"/>'+cloud(770,720,.4)+'<rect x="762" y="584" width="16" height="242" fill="#FFF3D6"/>'
    o+='<rect x="90" y="700" width="330" height="26" rx="12" fill="#A85F38"/><rect x="120" y="596" width="44" height="104" rx="8" fill="#2F9C95"/><rect x="170" y="616" width="38" height="84" rx="8" fill="#E77F5B"/><rect x="214" y="602" width="44" height="98" rx="8" fill="#E0A030"/>'+path('M310,700 L302,636 H378 L370,700 Z','#83577C')+path('M340,636 Q290,600 300,548 Q346,570 340,636 Z',HJT)+path('M340,636 Q342,560 392,540 Q402,600 340,636 Z',HJ_)
    return o+'<rect x="70" y="890" width="500" height="150" rx="36" fill="#D9654A"/><rect x="50" y="930" width="70" height="130" rx="30" fill="#BC4F38"/><rect x="520" y="930" width="70" height="130" rx="30" fill="#BC4F38"/>'
def ucap(y,ls,size,w=840):  # balon sabda: ekornya ke atas, ke lingkaran nama
    h=len(ls)*size*1.22+64
    return path(f'M505,{y+6} L540,{y-30} L575,{y+6} Z',CREAM)+f'<rect x="{530-w/2}" y="{y}" width="{w}" height="{h}" rx="46" fill="{CREAM}"/>'+''.join(f'<text class="s" x="530" y="{y+32+size*.92+i*size*1.22}" font-size="{size}" fill="{INK}" text-anchor="middle">{l}</text>' for i,l in enumerate(ls))
P={}
P[1]=ruang()+susu(520,1400,1.35)+gelas(300,1330,1.15)+kucing2(850,1330,.95,-1)+cap(['Apa yang ingin','kamu lakukan?'],340,76,'#6A2F1C')
P[2]=masjid(-60)+NM(540,500,150)+pil(['Sahabat: orang beriman yang','belajar langsung dari Nabi ﷺ'],830)+kelompok(540,1690,1.12)
P[3]=masjid(120)+badui_jalan(360,1760,1.12)+pil(['Badui: orang Arab yang','tinggal di padang pasir'],380,680)
P[4]=masjid(-60)+balon(150,520,780,['“Berhenti! Berhenti!”'],(500,520),66)+berdiri(540,1730,1.05)
P[5]=masjid(0)+el(540,920,262,250,CREAM)+el(300,1010,120,110,CREAM)+el(780,1010,130,115,CREAM)+el(700,1215,44,38,CREAM)+el(770,1300,26,22,CREAM)+f'<text class="t" x="540" y="1035" font-size="330" fill="{TEAL}" text-anchor="middle">?</text>'+cap(['Coba tebak!'],430,88,CREAM)
P[6]=masjid(-60)+NM(540,430,145)+ucap(690,['“Jangan hentikan dia','di tengah-tengah.','Biarkan dia.”'],60,760)+berdiri(540,1760,.98)
P[7]=masjid(-60)+NM(540,400,135)+ucap(650,['“Sesungguhnya kalian diutus','untuk memudahkan, dan tidak','diutus untuk menyulitkan.”'],50,820)+pil(['Diutus = diberi tugas'],945,520,HJT,CREAM)+berdiri(540,1760,.98)
P[8]=masjid(0)+NM(540,470,155)+pil(['Masjid tidak pantas','untuk kotoran'],770,600)+badui(540,1730,1.15)
def kartuikon(y,isi,t): return f'<rect x="130" y="{y+8}" width="800" height="250" rx="56" fill="{INK}" opacity=".14"/><rect x="130" y="{y}" width="800" height="250" rx="56" fill="{CREAM}"/>'+el(270,y+125,92,92,'#CDE8E0')+f'<g transform="translate(270 {y+125})">{isi}</g><text class="t" x="400" y="{y+146}" font-size="52" fill="{INK}">{t}</text>'
hati=path('M0,56 Q-74,4 -58,-34 Q-36,-66 0,-28 Q36,-66 58,-34 Q74,4 0,56 Z','#D9654A')+el(-28,-28,12,9,'#F2A08A',1,-30)
sajadah='<g transform="rotate(14)"><rect x="-40" y="-62" width="80" height="124" rx="8" fill="#2F6F73"/><rect x="-30" y="-52" width="60" height="104" rx="4" fill="#F2C879"/>'+path('M-22,46 V-12 Q-22,-34 0,-46 Q22,-34 22,-12 V46 Z','#2F6F73')+''.join(f'<path d="M{x},-62 v-9 M{x},62 v9" stroke="#F2C879" stroke-width="4"/>' for x in (-32,-16,0,16,32))+'</g>'
mushaf=path('M0,-26 Q-34,-52 -72,-40 V26 Q-34,16 0,40 Q34,16 72,26 V-40 Q34,-52 0,-26 Z',HJT)+path('M0,-34 Q-32,-56 -64,-46 V16 Q-32,8 0,30 Q32,8 64,16 V-46 Q32,-56 0,-34 Z','#FFFDF6')+''.join(f'<path d="M{a},{-26+i*14} q18,-6 34,4" stroke="#C9B58F" stroke-width="4" fill="none" stroke-linecap="round"/>' for i in range(3) for a in (-52,16))+'<path d="M0,-34 V30" stroke="#C9B58F" stroke-width="4"/>'
P[9]='<rect width="1080" height="1920" fill="url(#polos)"/>'+cap(['Masjid itu hanyalah untuk…'],400,62,CREAM,530)+kartuikon(500,hati,'Mengingat Allah')+kartuikon(800,sajadah,'Salat')+kartuikon(1100,mushaf,'Membaca Al-Qur’an')
def timba_tuang(x,y,s):  # tanpa gagang, mulut menghadap kanan bawah
    t=timba(0,0,1,112);t=t.replace('<path d="M-74,-130 Q0,-250 74,-130" fill="none" stroke="#8A5B34" stroke-width="12"/>','')
    return f'<g transform="translate({x} {y}) scale({s})">{t}</g>'
def P10():
    J,G,k='#7E9A5B','#637D44',1.15;X,Y=300,1640
    o=masjid(60)+el(775,1690,235,58,'#C9A86C',.55)+el(775,1690,205,46,AIR,.85)+el(765,1684,140,26,AL,.8)
    o+=garis(f'M{X+100},1232 Q{X+220},1220 612,1288',G,64)+belakang(X,Y,k,J,G,SB[1])
    o+=path('M700,1392 Q800,1420 806,1560 L812,1686 L726,1688 Q742,1540 690,1452 Z',AIR)+path('M722,1420 Q778,1450 780,1570 L784,1676 L758,1676 Q764,1550 716,1440 Z',AL)
    o+=timba_tuang(596,1318,1.02)+garis(f'M{X+92},1262 Q{X+200},1370 598,1392',J,64)+el(622,1392,34,31,KULG)+el(604,1300,32,30,KUL)
    return o+''.join(el(x,y,r,r*1.2,AIR) for x,y,r in [(690,1620,10),(870,1610,12),(910,1655,8),(650,1655,8)])
P[10]=P10()
duduk_=lambda x,y,w,c,g:el(x,y+22,w*1.02,20,INK,.2)+path(f'M{x-w},{y+14} Q{x-w*.95},{y-90} {x},{y-110} Q{x+w*.95},{y-90} {x+w},{y+14} Q{x},{y+36} {x-w},{y+14} Z',c)+path(f'M{x+w*.3},{y-92} Q{x+w*.95},{y-80} {x+w},{y+14} Q{x+w*.7},{y+26} {x+w*.35},{y+25} Z',g)
def lengan(x,y,mx,my,lx,ly,c,k,w): return garis(f'M{x},{y} Q{mx},{my} {lx},{ly}',c,w)+el(lx,ly,w*.52,w*.47,k)
lap=lambda x,y,c,r=0:f'<g transform="translate({x} {y}) rotate({r})">'+path('M-90,24 Q-104,-26 -50,-30 Q0,-46 56,-30 Q104,-22 88,22 Q0,44 -90,24 Z',c)+garis('M-60,-6 Q0,-22 62,-4 M-58,10 Q0,-6 60,12','#FFF3D6',5)+'</g>'
P[11]=ruang()+susu(530,1610,.98)+lap(420,1590,'#2F9C95',-6)+lap(650,1616,'#E77F5B',8)+duduk_(215,1770,180,'#83577C','#68425F')+duduk_(880,1778,140,'#2F6F73','#235457')+lengan(285,1475,345,1530,420,1582,'#68425F','#B98058',50)+anak(215,1760,.84,'#83577C','#68425F',jilbab=('#F4E6CC','#DCC7A2'))+lengan(815,1580,745,1590,655,1608,'#235457','#B98058',42)+anak(880,1770,.64,'#2F6F73','#235457')+f'<rect x="170" y="240" width="740" height="276" rx="50" fill="{CREAM}" opacity=".96"/>'+''.join(el(240,318+i*72,28,28,HJT)+f'<text class="t" x="240" y="{331+i*72}" font-size="38" fill="{CREAM}" text-anchor="middle">{i+1}</text><text class="s" x="296" y="{334+i*72}" font-size="46" fill="{INK}">{t}</text>' for i,t in enumerate(['Tarik napas','Beri tahu dengan lembut','Bereskan bersama']))
P[12]=masjid(0)+timba(540,1640,1.9)+f'<rect x="110" y="450" width="840" height="540" rx="64" fill="{CREAM}" opacity=".97"/>'+cap(['Yang belum tahu,',f'<tspan fill="{AD}">kita beri tahu</tspan>',f'<tspan fill="{AD}">dengan lembut.</tspan>'],580,66,INK,530)+f'<text class="s" x="530" y="812" font-size="42" fill="#56605E" text-anchor="middle">HR. Bukhari 220, 6025, 6128</text><text class="s" x="530" y="866" font-size="42" fill="#56605E" text-anchor="middle">HR. Muslim 284, 285</text><text class="t" x="530" y="944" font-size="48" fill="{BR}" text-anchor="middle">Satu Kisah, Satu Kebaikan</text>'
# ---------- halaman ----------
E='';t=0
for i,(d,v,k,vo,au,gr) in enumerate(N,1):
    E+=f'<article><div class="f"><svg viewBox="0 0 1080 1920" role="img" aria-label="Sketsa adegan {i}">{P[i]}<rect width="1080" height="1920" filter="url(#g)" opacity=".16" style="mix-blend-mode:multiply"/></svg></div><h2><b>{i}</b><span>{mm(t)}–{mm(t+d)}</span></h2><p>{html.escape(bersih(vo).strip(chr(34)).replace(chr(34)+" "+chr(34)," "),quote=False)}</p><p class="m">Gerak: {html.escape(gr,quote=False)}.</p></article>';t+=d
hal=kp[kp.index("exec(b3[b3.index(\"tail=src"):kp.index("H=H.replace('Storyboard 3")];exec(hal)
H=H.replace('Storyboard 3: Air Zamzam','Storyboard: Tamu yang Keliru di Masjid').replace('<title>Storyboard Air Zamzam','<title>Storyboard Tamu yang Keliru')
H=re.sub(r'<p>Satu Kisah, Satu Kebaikan\..*?</p></header>',f'<p>Satu Kisah, Satu Kebaikan. 12 adegan, ±{TOT:.0f} detik, 9:16. Gayanya sama dengan tiga video sebelumnya. Masjid digambar polos dan bukan gambaran masjid tertentu. Kejadian buang air tidak digambar. Subtitle belum digambar. Semua benda masih sketsa dari kode.</p></header>',H)
gr=lambda i,a,b:f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
H=H.replace('<linearGradient id="dusk"',gr('teduh','#BFE0E2','#EAF3E4')+gr('polos','#3F8A87','#7DB3AA')+'<linearGradient id="dusk"',1)
exec(H);assert H.count('<article')==12;open(D+'storyboard.html','w').write(H)
