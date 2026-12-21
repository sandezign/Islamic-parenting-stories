"""Memotret storyboard.html menjadi storyboard.png. Pakai: python3 potret_storyboard.py <folder video>"""
import pathlib,re,shutil,subprocess,sys,tempfile
CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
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
        ukur.write_text(asal.read_text()+"<script>addEventListener('load',()=>document.fonts.ready.then(()=>document.documentElement.dataset.tinggi=Math.ceil(document.body.getBoundingClientRect().bottom)))</script>")
        dom=chrome(profil,'--window-size=1500,1000','--dump-dom',ukur.as_uri()).stdout
    finally: ukur.unlink(missing_ok=True)
    m=re.search(r'data-tinggi="(\d+)"',dom)
    if not m: sys.exit('Tinggi halaman tidak terbaca.')
    lama=tujuan.stat().st_mtime_ns if tujuan.exists() else 0
    r=chrome(profil,f'--window-size=1500,{m[1]}',f'--screenshot={tujuan}',asal.as_uri())
finally: shutil.rmtree(profil,ignore_errors=True)
if not tujuan.exists() or tujuan.stat().st_mtime_ns==lama: sys.exit('Potret gagal: '+r.stderr[-500:])
print(tujuan,f'1500x{m[1]}')
