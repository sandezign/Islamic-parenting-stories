"""Memotret storyboard.html menjadi storyboard.png, plus satu gambar besar per adegan di .adegan/. Pakai: python3 potret_storyboard.py <folder video>"""
import pathlib,re,shutil,subprocess,sys,tempfile
CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
if not pathlib.Path(CHROME).exists(): CHROME=shutil.which('google-chrome') or shutil.which('chromium') or CHROME  # Linux
if len(sys.argv)!=2: sys.exit(__doc__)
folder=pathlib.Path(sys.argv[1]).resolve()
asal=folder/'storyboard.html'
if not asal.exists(): sys.exit(f'Tidak ada {asal}')
if not pathlib.Path(CHROME).exists(): sys.exit('Google Chrome tidak ditemukan.')
tujuan=folder/'storyboard.png'
# Salinan ukur harus sefolder dengan aslinya supaya gambar relatif tetap terbaca.
ukur=folder/'.ukur-storyboard.html'
def chrome(profil,*arg):
    return subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars',f'--user-data-dir={profil}','--virtual-time-budget=15000',*arg],capture_output=True,text=True,timeout=120)
profil=tempfile.mkdtemp()
try:
    try:
        ukur.write_text(asal.read_text()+"<script>addEventListener('load',()=>document.fonts.ready.then(()=>{document.documentElement.dataset.kotak=[...document.querySelectorAll('article .f')].map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(Math.round).join(',')}).join(';');document.documentElement.dataset.tinggi=Math.ceil(document.body.getBoundingClientRect().bottom)}))</script>")
        dom=chrome(profil,'--window-size=1500,1000','--dump-dom',ukur.as_uri()).stdout
    finally: ukur.unlink(missing_ok=True)
    m=re.search(r'data-tinggi="(\d+)"',dom)
    if not m: sys.exit('Tinggi halaman tidak terbaca.')
    k=re.search(r'data-kotak="([^"]*)"',dom)
    kotak=[list(map(int,x.split(','))) for x in k[1].split(';')] if k and k[1] else []
    besar=pathlib.Path(profil)/'besar.png'
    lama=tujuan.stat().st_mtime_ns if tujuan.exists() else 0
    r=chrome(profil,f'--window-size=1500,{m[1]}',f'--screenshot={tujuan}',asal.as_uri())
    if kotak:
        chrome(profil,f'--window-size=1500,{m[1]}','--force-device-scale-factor=2',f'--screenshot={besar}',asal.as_uri())
        adegan=folder/'.adegan';adegan.mkdir(exist_ok=True)
        for f in adegan.glob('*.png'): f.unlink()
        n=len(kotak);cabang=''.join(f'[s{i}]' for i in range(n))
        saring=f'[0:v]split={n}{cabang};'+';'.join(f'[s{i}]crop={w*2}:{h*2}:{x*2}:{y*2}[o{i}]' for i,(x,y,w,h) in enumerate(kotak))
        keluar=[a for i in range(n) for a in ('-map',f'[o{i}]','-frames:v','1',str(adegan/f'{i+1:02d}.png'))]
        potong=subprocess.run(['ffmpeg','-y','-v','error','-i',str(besar),'-filter_complex',saring,*keluar],capture_output=True,text=True)
        if potong.returncode: sys.exit('Potret adegan gagal: '+potong.stderr[-500:])
finally: shutil.rmtree(profil,ignore_errors=True)
if not tujuan.exists() or tujuan.stat().st_mtime_ns==lama: sys.exit('Potret gagal: '+r.stderr[-500:])
print(tujuan,f'1500x{m[1]}',f'· {len(kotak)} adegan di .adegan/')
