# 3D motoru (three.js, GPU'suz headless Chromium)

Ne yapar: 2D (cairo) yerine gerçek 3D sahne çizer: Pamuk, Tospik, balon, çayır, ağaç, bulut; yazılar 2D bindirme.
Ses, TTS, zaman çizelgesi, müzik ve altyazı **eski düzenle aynıdır** (`kit.py`); yalnız görüntü `render3d.js` ile çizilir.

Dosyalar
- `motor.js`: karakterler (`makePamuk`, `makeTospik`), nesneler (`makeBalloon`, `makeCloud`, `makeTree`, `makeFlower`, `makeStar`), dünya (`meadow`, `lights`), yazı (`T`, `RT`, `RR`), kamera (`camKeys`), animasyon yardımcıları (`pop`, `bounce`, `sstep`).
- `bolum_<ad>.js`: sahneler (`export const scenes = {s0:{build(w),frame(w,t,dur,cues,lens)}, ...}`). Örnek: `bolum_balon.js`.
- `../k3d.py`: `Scene3D(lines, "s0", ...)` (kit.Scene gibi, ama çizimi JS yapar), `build3d`.
- `../calistir3d.py ep3d_adi`: üretir (loudnorm dahil), çıktı `/home/claude/work/final/`.
- `../ep3d_balon.py`: örnek bölüm (EPISODES + JS = "bolum_balon").

Kurulum (kur.sh'ın sonuna eklendi): `cd uretim/k3d && npm i three` (node_modules git'e girmez). Playwright zaten kurulu.

Kare kontrolü (tek kare): `NODE_PATH=$(npm root -g) node k3d/render3d.js <zaman_cizelgesi.json> <klasor> 1280 720 bolum_balon 1 <sahne> <saniye>` → `<klasor>/still.jpg`.
Zaman çizelgesi: `python3 -c "import ep3d_balon as m,k3d;print(k3d.timeline_json('test',m.S))"`.

Hız: makinede 2 çekirdek var, GPU yok; ~0,5 sn/kare (2 paralel sayfa). 3 dakikalık video ≈ 30 dk. Süre kısıtı varsa 15 kare/sn çizip her kareyi ikiye katlamak yarıya indirir.
Kurallar: ölçek 0 sorun değil (three), ama `pop()` 0'dan başlar; görünürlüğü `visible` ile yönet. Sahne sonu/başı beyaz geçiş `fade` ile.
