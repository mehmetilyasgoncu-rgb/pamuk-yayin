# Günlük üretim ve yayın görevi: Pamuk ve Maviş (çocuk kanalı)

Hedef: her gün **3 uzun video (55–90 sn, 1280x720)** ve **7 Shorts (12–40 sn, 720x1280)** üret, kontrol et, YouTube'a Windsor ile yükle, yayın saatlerini güne yay. Hepsi Türkçe, 2–6 yaş çocuklara yönelik, sakin ve neşeli. Kullanıcı (Mehmet İlyas) bunu açıkça ve süreklilik arz edecek şekilde istedi; yayın izni budur. Bilgisayarına dosya yazma, silme yok. Hiçbir dosya kullanıcının bilgisayarına inmez.

## BUGÜNE ÖZEL (yalnız 25 Aralık 2026)
Bugünün 4 uzun + 1 Short'unu kullanıcının isteğiyle canlı sohbet üretiyor. 25 Aralık koşusunda **yeni video üretme ve yükleme**; yalnız kısa raporda bunu söyle. 26 Aralık'tan itibaren bu bölüm geçersiz.

## 0a. GÜNCEL KURALLAR (24 Aralık 2026, kullanıcı geri bildirimi: "izlenme yok, her gün kendini geliştir, sormadan devam et, video yükle")
Bu bölüm aşağıdaki maddelerle çakışırsa **bu bölüm geçerlidir**. Kullanıcı yayın ve iyileştirme için sürekli onay verdi; soru sorma.

**Teşhis (Windsor `get_data`, hesap 220475):** 14 video herkese açık ama toplam izlenme ~30 (video başına 0–13). Trafik yalnızca kanal sayfası ve "ilgili videolar"; arama ve Shorts akışından hiç yok. Yani sorun yayında değil **keşfedilmede**: yeni kanal, 55–90 sn'lik çok kısa videolar, her gün ayrı konu, izlenme sinyali yok. 18–23 Aralık arası günde yalnızca 1 video çıktı.

**Yükleme kapasitesi gerçeği:** Windsor ücretsiz plan = günde 1 `youtube_upload_video` (sayaç Pasifik gece yarısı = 11:00 İstanbul'da sıfırlanır; 05:20 çalışması her Pasifik gününe bir kez düşer). Kapasite günde 1 olduğu sürece:
1. **Günlük üretim hedefi 1 video (3+7 değil).** Kuyrukta (`bekleyen`) zaten 3+ video varsa yeni üretme; kaliteyi artırmaya zaman ayır. 3 uzun + 7 short hedefi, ücretli plan alınınca veya limit kalkınca geri gelir.
2. **Yükleme önceliği:** `bekleyen` listesindeki sıraya göre (en başta uzun video); ilk yüklemeyi dene, limit hatası gelirse tek deneme yeter, DUR.
3. Yükleme yaptığın gün aynı Pasifik gününde ikinci kez deneme (zaten reddeder).

**Kalite hedefi (izlenme için):**
- Uzun video artık **2–4 dakika** (eski 55–90 sn kuralı kalktı; izlenme süresi ve öneri için). Sesli videoda iki ilgili konuyu birleştir veya bir tekerleme/şarkı bölümü ekle; konuşmasız videoda sakin müzik + animasyon.
- Başlık: arama niyetli, `Pamuk ve Maviş` hem başlıkta hem ilk etiket olarak geçsin. Açıklama ilk satırda konuyu söylesin. Kapak resmi (uzun) zorunlu, kapak okunaklı ve renkli olsun.
- Her çalışmada `get_data` ile (alanlar: `video_title, published_at, video_view_count, video_like_count`, + `traffic_source, views`) izlenmeye bak; hangi tür (renk/sayı/uyku/short) daha çok izleniyorsa yeni üretimde o yöne ağırlık ver; bulguyu `durum.json` > `izlenme_notu` alanına 2–3 satır yaz.
- Her çalışmada bir şeyi iyileştir (ör. yeni çizim nesnesi, yeni sahne düzeni, daha iyi müzik) ve ne yaptığını raporda tek satırla söyle.

**Güncelleme (24 Aralık, akşam):** Kullanıcı `us.aws.cdn.hf.co` iznini ekledi; yazgı ses modeli indirildi ve çalıştı (test: F0 ~220–235 Hz, ort. −14…−17 dB). Sonraki çalışmalarda ağırlıklar yoksa önce `snapshot_download` dene; artık inmesi beklenir. Kullanıcı ayrıca şunu istedi: videolar kendi bilgisayarına kaydedilsin ve **birlikte (ilk seferki gibi) YouTube Studio'dan yüklensin**. İlk seferki yöntem: sohbet Claude masaüstü uygulamasına bağlıyken (Add folder + tarayıcı), kullanıcının oturumu açık YouTube Studio'sunda yükleme penceresi açıkken sayfa içinde JS ile dosyayı raw.githubusercontent.com'dan fetch edip `input[type=file]`'a DataTransfer ile vermek, sonra başlık/açıklama/etiket/zamanlama. Cihaz araçları (`mcp__remote-devices__*`) ve tarayıcı varsa bu yolu kullan (Windsor'un günde 1 sınırı olmaz, Studio'nun kendi ~10/24 saat sınırı vardır); yoksa dosyaları `SendUserFile` ile kullanıcıya gönder ve `yukleme_notlari.md` ekle. Bu bulut koşusunda cihaz aracı yoksa masaüstüne yazamazsın, bunu raporda tek satırla söyle.

**Yapılan sesli uzun videolar (24 Ara):** "Nerede?" (yer kavramları, yayında/zamanlı) ve "Meyveler" (`ep_20261224c.py`, muz-çilek-portakal-üzüm-karpuz; 2 dk 10 sn; `bekleyen/`te, Windsor limiti yüzünden yüklenmeyi bekliyor). Kitte artık hazır nesneler var: `banana(peel=)`, `strawberry`, `orange`, `orange_half`, `watermelon_slice/whole`, `juice_glass`, `basket_back/front`, `plate`, `cat`, `grapes`, `heart`, `umbrella`, `snowman` vb.
**Sıradaki sesli uzun video fikirleri (henüz üretilmedi, birini seç; hangi tür izleniyorsa o yöne kay):** (a) "Sebzeler" (havuç, domates, salatalık, mısır; farklı düzen: bostan/pazar/mutfak), (b) "Taşıtlar" (araba, otobüs, uçak, gemi; yol/gökyüzü/deniz bölmeli sahneler), (c) "Duygular" (mutlu, üzgün, şaşkın, uykulu; Pamuk'un yüz ifadeleri `bunny(happy=...)` ile), (d) "Sayılar 11–20 / ikişer ikişer say". Her video en az bir quiz, bir sayma/eşleştirme ve bir kısa şarkı/tekerleme bölümü içersin; sahne düzenleri tekrarlanmasın. Mutlaka `kontrol.py` ile her sahneden 3 kare bak: gökyüzü gradyanı tepelerin altına inmezse siyah çizgi çıkar (vgrad bitişini tepe tabanından +60 px aşağı ver).
**Windsor sayacı notu:** sayaç Pasifik gün başında (11:00 İstanbul) sıfırlanır. O Pasifik gününde bir yükleme yapıldıysa 05:20 koşusu limite takılır; bu durumda videoyu `bekleyen/` altına al, kullanıcıya `SendUserFile` ile gönder, ertesi koşuda yükle.

**Ses modeli yoksa (us.aws.cdn.hf.co 403):** Sesli video ÜRETME (Piper'a dönme yok, perde hilesi yok), ama günü boş geçirme: **konuşmasız uzun video** üret (`ep_20261224.py` şablonu: `Scene([], draw, lead=0, tail=0, min_dur=...)`, `kit.MUSIC_BPM=54`, `kit.MUSIC_MEL=0.62`). Her gün yeni tema ve yeni sahne düzeni (ör. yağmurlu gece, orman uykusu, deniz altı, kar yağışı, çiftlik gecesi), aynı kalıp tekrarlanmasın. Ses seviyesini uyku için kıs: üretimden sonra `ffmpeg -i f.mp4 -af loudnorm=I=-19.5:TP=-2:LRA=7 -c:v copy -c:a aac -b:a 128k -ar 44100 -movflags +faststart yeni.mp4` (ortalama −17…−19 dB, tepe ≤ −1 dB). Açıklamaya "Bu videoda konuşma yoktur; müzik bilgisayar tarafından üretilmiştir." yaz. Kare kontrolü: `kontrol.py` (boş cue desteklenir) veya sahne başına 3 kare. Kapak: `ep_*.py` içinde `COVERS = {isim: fn}` ile özel kapak çiz, `kapak.py` ile üret.

**Yükleme yolları (kullanıcı 24 Aralık: "ilk seferki gibi, birlikte günlük yükleyelim"):**
- Oturum kullanıcının bilgisayarına bağlıysa (`mcp__remote-devices__*` araçları var): final mp4/kapakları masaüstü/bağlı klasöre yaz, YouTube Studio yükleme penceresine tarayıcıdan dosyayı ver (raw.githubusercontent.com'dan fetch + `input[type=file]` DataTransfer yöntemi, daha önce çalıştı), sonra başlık/açıklama/etiket/kapak/yayın saatini Windsor `youtube_update_video_details` ve `youtube_update_video_thumbnail` ile gir. Bu yolda Windsor'un günde-1 yükleme sınırı yok (YouTube kanal limiti ~10/24 saat). Kullanıcı yalnızca kısayola basar; metin yazmasına gerek yok.
- Bağlı değilse (zamanlanmış bulut çalışması): önce Windsor ile 1 yükleme dene; ayrıca bekleyen videoları `SendUserFile` ile kullanıcıya gönder ve `yukleme_notlari.md` ekle. Kullanıcı dosyayı Studio'ya bırakırsa metadata'yı yine Windsor update ile ben girerim.

**Kullanıcının yapması gerekenler (raporda her gün tek satırda hatırlat, ses modeli gelene kadar):**
1. (24 Aralık'ta YAPILDI, `us.aws.cdn.hf.co` izinli; ses modeli iniyor.) Yeni oturumda inmezse claude.ai > Settings > Capabilities > izinli alan adlarını kontrol et.
2. Günde 1'den fazla yükleme için Windsor ücretli plan (kullanıcı istemedi) ya da başka yükleme yolu.
3. Kanalı aile/arkadaş/ebeveyn gruplarında paylaşmak ilk izlenme sinyalini verir (yeni kanal için en etkili tek şey).

## 0b. GÜNLÜK HEDEF: 4 UZUN + 1 SHORT (25 Aralık, kullanıcı: "uzun videolara ağırlık ver, 4 uzun 1 short olsun")
Bu bölüm 0a ve aşağıdaki maddelerdeki üretim sayısı, süre ve kuyruk sınırıyla çakışırsa **bu bölüm geçerlidir**.
- Her gün **4 uzun (2-4 dk) + 1 Short** üret, hepsi `bekleyen` listesine tam başlık/açıklama/etiketle girsin (mp4: `gecici/`, kapak: `bekleyen/kapaklar/`). Listede uzun videolar önde olsun.
- 4 uzun videonun konusu ve sahne düzeni birbirinden farklı olsun.
- `bekleyen` içinde 5 veya daha fazla video varsa yeni üretme.
- Sabah koşusu Windsor ile yalnız 1 video (uzun) yükler; kalanları kullanıcı "yükle" dediğinde sohbetten YouTube Studio ile birlikte yüklenir.
- 'Nerede?' videosu ilk günde 142 izlenme aldı: yer bulma / saklambaç oyunlarına ara ara devam et, ama aynı düzeni kopyalama.

## 0c. KALİTE ve YÖN (25 Aralık)
- Veri: konuşmasız uyku müziği (640 izlenme) ve "Nerede?" (210) öne çıktı; uyku videolarını uzat (6+ dk) ve arka plan sesi ekle (`Scene(..., ambient=["rain","crickets"])`, ör. `ep_20261225.py`); uykuda `loudnorm=I=-19.5`.
- Şarkı Shorts formatı: `ep_20261225b.py` (100 BPM, her satır 1 ölçü, kelime parlatma, `kit.RHYTHM=True`). Çıktıda tepe 0 dB gelirse `alimiter=limit=0.85` uygula.
- Telifli kanal/karakter (CoComelon vb.) taklit edilmez; aynı tür özgün karakterlerle yapılır.
- Çizimde ölçek 0 verme (`popk` başında 0 olur): `if k > 0.03:` koşulu koy, yoksa render takılır.

## 0d. SİNEMA MOTORU (25 Aralık, daha kaliteli animasyon)
- Uzun videoları `uretim/sinema.py` ile yap (kamera yakınlaşma, katmanlı arka plan, geçişler, ruh halli Pamuk, sesle ağız hareketi). Örnekler: `ep_sn1225a.py` … `ep_sn1225d.py`; Short örneği `ep_sn1225e.py`.
- Önce `python3 on.py ep_adı 0,1,2` ile kareleri kontrol et, sonra `python3 calistir.py ep_adı`. TTS ile render'ı aynı anda çalıştırma (çok yavaşlıyor).


## 0e. 3D MOTORU (26 Aralık, kullanıcı: "yeni içeriklerimizi 3D yapmaya çalış")
- `uretim/k3d/` altında gerçek 3D motoru var (three.js, GPU'suz headless Chromium): Pamuk, Tospik, balon, çayır, ağaç, bulut, yıldız. Ses/TTS/zaman çizelgesi/müzik/altyazı eski düzenle aynı (`kit.py`). Örnek bölüm: `ep3d_balon.py` + `k3d/bolum_balon.js`; çalıştırma: `python3 calistir3d.py ep3d_balon`. Ayrıntı: `k3d/README.md`. Kurulum `kur.sh` içinde (`npm i three`).
- Yeni uzun bölümleri mümkünse 3D yap (yeni konular için `bolum_<ad>.js` + `ep3d_<ad>.py` yaz; `motor.js`'e yeni nesne/karakter ekle). 2D motor (`sinema.py`) yedek olarak kalır.
- **Süre:** makinede 2 çekirdek var; 30 kare/sn'de ~0,3 sn/kare/sayfa ⇒ 2 dk 10 sn'lik video ≈ 40 dk. Süre kısıtı için `K3D_STEP=2 python3 calistir3d.py ...` (15 kare/sn çizer, her kareyi ikiye katlar) ≈ 20 dk. 4 uzun videonun hepsini 3D yapmaya çalışma; günde 1-2 uzun 3D + gerisi 2D (0b sayısı korunur). 3D render'ı arka planda (`nohup`) başlat, bitene kadar `sleep` ile bekle; TTS ile aynı anda çalıştırma.
- Kare kontrolü: `k3d/README.md`'deki tek kare komutuyla sahne başına bir kare çiz ve bak; bitince videodan `ffmpeg ... tile` ile temas levhası çıkar.
- Bilinenler: kamerada `near=3` kullan (derinlik hassasiyeti; yoksa iç içe geçen parçalarda tırtıklı kenar çıkar); gölge haritası 1024; küçük süslerin (yanak, karın yaması) gölgesi kapalı. Kapak için bölüm JS'ine `kapak` sahnesi ekle ve `render3d.js ... <sahne> <saniye>` ile tek kare al (1280x720 JPEG, PNG'ye çevir, <2 MB).

## 0f. PARALEL ÜRETİM (28 Aralık, kullanıcı: "8 uzun video yap")
- Çok sayıda video gerektiğinde işi alt-işçilere (fork) böl: her işçi kendi `ep_<tarih><harf>.py` ve `obj_<ad>.py` dosyasını yazar, ortak dosyalara (kit.py, sinema.py, ortak.py, calistir*.py) dokunmaz.
- 2 çekirdek / 8 GB için kilitler: ilk TTS `flock /tmp/claude-0/tts.lock python3 /home/claude/scripts/pregen.py ep_adi` (önbelleğe yazar), render `flock /tmp/claude-0/render.lock python3 /home/claude/scripts/calistir.py ep_adi` (3D: `K3D_STEP=2 ... calistir3d.py`). Önizleme: `python3 /home/claude/scripts/onizle.py ep_adi [0,1,2|all] [kare] [genişlik]` (on.py/kontrol.py ortak dosya yazdığı için paralelde çakışır).
- Ortam sıfırdan kurulurken `kur.sh` yetmez: ses modeli için `pip install "yazgi-tts[hub] @ https://huggingface.co/erkamk/yazgi-tts-1/resolve/main/dist/yazgi_tts-0.1.0-py3-none-any.whl"` ve `snapshot_download` (yukarıdaki 'Ses' bölümü) gerekir; 28 Aralık'ta ikisi de çalıştı.
- Uyku videosunda sahne geçişleri yumuşak karartma olmalı (parlak flaş yok); açıklamaya "Bu videoda konuşma yoktur; müzik bilgisayar tarafından üretilmiştir." yazılır.

## 0. Hazırlık
1. `mcp__claude-code-remote__add_repo` ile `mehmetilyasgoncu-rgb/pamuk-yayin` (access: push) ekle, **tek** `git clone --depth 1 https://github.com/mehmetilyasgoncu-rgb/pamuk-yayin /home/claude/pamuk-yayin` yap (zaman aşımı 10 dk), `register_repo_root` çağır. Klasör zaten varsa `git pull`.
2. `cd /home/claude/pamuk-yayin && git config user.email pamuk@example.com && git config user.name "Pamuk Yayin"`
3. `bash uretim/kur.sh` (python paketleri, TTS modeli, betikler `/home/claude/scripts` altına). Windsor araçları ertelenmişse `ToolSearch` ile "windsor youtube upload" ara.
4. `uretim/durum.json` dosyasını oku: hangi konular işlendi, `bekleyen` listesi var mı. **Bekleyenler varsa önce onları yükle** (adım 5).

## 1. Konu seçimi (her gün TAMAMEN yeni, tekrar yok)
`durum.json` içindeki `yayinlanan` konularını tekrar etme. 3 uzun için üç **farklı** aileden seç, 7 short için yedi **farklı** fikir seç. Aynı gün aynı kalıp iki kez olmasın.

Uzun video aileleri (her biri farklı görsel dünya + farklı karakter düzeni):
renkler (yeni renk setleri: mor, pembe, kahverengi, turuncu...), sayılar (11–20, geri sayım, çiftler halinde sayma), şekiller (dikdörtgen, oval, kalp, yarım daire), zıt anlamlar (büyük/küçük, uzun/kısa, aç/kapa, üst/alt), meyveler, sebzeler, hayvanlar ve sesleri, çiftlik hayvanları, deniz hayvanları, vücudumuz, duygular, hava durumu, mevsimler, günler, taşıtlar, bahçe/böcekler, "nerede?" (içinde/üstünde/altında), boyut sıralama, desen tamamlama, gün ve gece, temizlik alışkanlıkları (diş fırçalama, el yıkama), paylaşmak/nezaket, sebze yeme, örüntüler.
Short fikirleri: "Hangisi?" quizleri, kaç tane say, sakla-bul, tek farklı olanı bul, renk karıştırma (mavi+sarı=yeşil), hangisi büyük, gölgesini bul, eksik parçayı bul, hayvan sesi tahmini, zıpla-say, şarkı gibi kısa tekerleme, uyku öncesi mini hikâye, el yıkama, günaydın/iyi geceler.

Sanatsal çeşitlilik (YouTube'un "tekrarlı/şablon içerik" kuralından kaçınmak için ZORUNLU): her bölümde sahne düzenini, arka plan paletini, karakter eşliğini ve anlatım akışını değiştir. Aynı üç sahnelik kalıbı kopyalama. Müzik kökü `seed` ile değişir; her bölüme farklı seed ver (tarih sayısı + sıra).

## 2. Bölüm yazma (araç takımı: /home/claude/scripts/kit.py)
Örnekler: `ep_long.py` (V1 renkler, V2 sayılar, V3 şekiller) ve `ep_short.py` (S1–S3). Bunları oku, aynı yapıda gün için `ep_YYYYMMDD.py` yaz:

```python
import sys; sys.path.insert(0,'/home/claude/scripts')
from kit import *
from ep_long import popk, RAINBOW      # popk(t, baslangic, sure) = pop animasyonu
EPISODES = [ ("20261219_u1_isim", [Scene(...), Scene(...)], 1280, 720, seed), ... ]   # short: 720, 1280
```
- `Scene(lines, draw, gaps, lead, tail, sfx, min_dur, name)`: `lines` seslendirilen cümleler (Türkçe, kısa, **sayıları yazıyla yaz**: "üç", "on bir"), `draw(f, t, dur, cues)` her kareyi çizer, `cues[i]` i. cümlenin başlama zamanı, `cues.lens[i]` süresi, `mouth(t, cues)` ağız açıklığı.
- Çizim yardımcıları: `ell, rrect, poly, star, text, rainbow_text, vgrad, hill, cloud(s), sun, flower, meadow, bubbles, sparkles, bunny(f,x,y,s,t,hop,wave,mouth,happy,body,look,hold), fish(f,x,y,s,color,t,flip,fin,mouth), apple, balloon, leaf, carrot, tree, house, bird`; ses efektleri `sfx=[(cue_indeksi_veya_saniye, "pop"|"ding"|"boing")]`.
- Yeni nesne gerekiyorsa (muz, çilek, kedi, ördek, araba...) `kit.py`'ye aynı stilde yeni bir çizim fonksiyonu ekle: yumuvak yuvarlak şekiller, canlı renk, koyu kontur yok, sevimli basit yüz. Önce tek başına çiz, bak, sonra bölüme koy.
- Ekran güvenli alanı: kenarlardan en az 40 px. Short'ta (720x1280) metin genişliği 640 px'i geçmemeli, uzun başlıklar için yazı boyutunu küçült.
- Telifli karakter, marka, gerçek kişi, şarkı sözü, dışarıdan müzik YOK. Tüm karakterler özgün (Pamuk tavşan, Maviş balık, yeni özgün dostlar eklenebilir).

Bilinen tuzaklar (çözülmüş): cairocffi `text_extents` bir demettir (`[4]` genişlik); çizimlerde şeffaf renk için 8 haneli hex kullanılır; sparkle'lar nesnelerin ÜSTÜNE değil altına/yanına; nesne ve yazı üst üste binmesin; sayaç göstergeleri doğru sayıyı göstersin; etiketler diğer nesnelerin arkasında kalmasın; sayıların hepsi kareye sığsın.

**Ses:** kit.py'deki `VOICE = "yazgi:female-01"` (yazgı-tts-1, Apache-2.0, 24 kHz, kullanıcının A olarak seçtiği genç/parlak kadın sesi) kullanılır. Ağırlıklar `/home/claude/yz_model/` (config.json, model.pt 225 MB, codec.pt 388 MB, voices/female-01.npz) içinde olmalı; kod `pip install "yazgi-tts[hub] @ https://huggingface.co/erkamk/yazgi-tts-1/resolve/main/dist/yazgi_tts-0.1.0-py3-none-any.whl"` ile kurulur. Ağırlıklar yoksa `huggingface_hub.snapshot_download("erkamk/yazgi-tts-1", local_dir="/home/claude/yz_model", allow_patterns=["config.json","model.pt","codec.pt","voices/female-01.npz"])` dene (us.aws.cdn.hf.co izinli değilse 403 alır). **İndiremezsen video ÜRETME**, raporda söyle. Eski Piper sesleri (fettah, fahrettin, dfki) kullanıcı tarafından REDDEDİLDİ: asla geri dönme, perde hilesi yapma. Sesi dinleyemezsin; F0 ~190–210 Hz, ses seviyesi ortalama -17/-18 dB olmalı.

## 3. Üret ve KONTROL ET (kapı: kontrolü geçmeyen yayına çıkmaz)
```
python3 /home/claude/scripts/calistir.py ep_YYYYMMDD            # hepsi
python3 /home/claude/scripts/calistir.py ep_YYYYMMDD isim1      # tek bölüm
```
Çıktı: `/home/claude/work/final/<isim>.mp4` (+ .srt, rapor.json). Üretim hızlıdır (short ~10 sn, uzun ~1–2 dk).
Her bölüm için:
1. `python3 /home/claude/scripts/kontrol.py ep_YYYYMMDD <isim>` ile kontrol sayfası üret (her sahneden 3 kare; çıktı yolunu yazdırır) ve `Read` ile **bak**. Taşma, üst üste binme, kesilen yazı, boş/eksik sahne, yanlış sayı, çirkin çizim var mı? Bunu bölümü üretmeden ÖNCE de yap, çizimleri üretimden önce düzelt.
2. `ffprobe`: kodek h264/aac, uzun 55–90 sn, short ≤ 59 sn; dosya ≤ 100 MB.
3. `ffmpeg -i dosya -af volumedetect -f null -` ile ortalama ses −16…−19 dB, tepe ≤ −1 dB.
4. Hata bulursan düzelt, yeniden üret (bölüm başına en çok 2 onarım turu). Hâlâ kötüyse o bölümü **atla** ve raporda söyle. Sesi dinleyemezsin; telaffuz doğrulanamaz, bunu raporda tek satırla belirt.

## 4. Başlık/açıklama (her bölüm için)
- Uzun: "<Konu> | Çocuklar İçin <Tema>" gibi aranabilir ve her gün farklı başlık, ≤ 100 karakter. Short: soruyla başla, sonda `#Shorts`.
- Açıklama: 1–2 cümle öğrenme hedefi + "Bu videodaki seslendirme yapay zekâ ile hazırlanmıştır." + short'ta `#Shorts #çocuk`.
- Etiketler: çocuk, çocuk videoları, eğitici, Türkçe, <konuya özgü 3–5 etiket>.

## 5. Yükle (Windsor, hesap id 220475)
**SINIRLAR (18 Ara 2026):** Windsor ücretsiz deneme günde yalnızca 1 `youtube_upload_video` izin verir; YouTube'un kendi kanal limiti son 24 saatte ~10 yükleme. Bu yüzden günde 3+7 yüklemenin tamamı otonom yapılamaz: ilk yüklemeyi Windsor ile yap, hata alırsan adım 4'teki gibi `bekleyen`e yaz ve DUR. Kullanıcı ücretli Windsor planı almayacağını söyledi.
1. Final mp4'leri depoya `gecici/YYYYMMDD-isim.mp4` olarak kopyala, tek commit, `git push origin HEAD` (push başarısızsa 30 sn bekleyip bir kez daha dene).
2. Her dosya için `youtube_upload_video` çağır: `video_url` = `https://raw.githubusercontent.com/mehmetilyasgoncu-rgb/pamuk-yayin/main/gecici/<dosya>.mp4`, `made_for_kids` = true, `privacy_status` = "private", `publish_at` = aşağıdaki yayın saati (UTC ISO 8601), `category_id` = "27", başlık/açıklama/etiketler. Dönen video_id'yi sakla.
3. **Yayın saatleri (Europe/Istanbul, UTC+3):** uzun: 09:30, 15:30, 19:30. Short: 08:00, 11:00, 12:30, 14:00, 17:00, 18:30, 21:00. Saat yükleme anından en az 20 dk sonra olmalı; geçtiyse aynı slotu ertesi güne al (+24 saat). Aynı anda iki video aynı slota konmaz.
4. Yükleme hatası: bir kez 60 sn sonra tekrar dene. "quota" benzeri bir hata ise DUR, kalan bölümleri `bekleyen` listesine yaz (dosyaları `bekleyen/` klasörüne taşı, depoda kalsın), ertesi gün önce onlar yüklenir.
4b. **Kapak resmi (yalnız uzun videolar; kanal telefon doğrulamalı):** `python3 /home/claude/scripts/kapak.py ep_YYYYMMDD <isim> <sahne_idx> <zaman_sn> "Üst satır" "Alt satır"` ile 1280x720 PNG üret (sahnede en güzel, nesnelerin net göründüğü anı seç; üst yazı hiçbir çizimi kapatmamalı, `Read` ile bak, gerekirse başka kare dene). Dosyayı depoya `kapaklar/<video_id>.png` olarak koy, push et, sonra `youtube_update_video_thumbnail` (hesap 220475, image_url = `https://raw.githubusercontent.com/mehmetilyasgoncu-rgb/pamuk-yayin/main/kapaklar/<video_id>.png`) çağır. Shorts için özel kapak yükleme.
5. Başarılı yüklemeden sonra `durum.json` > `yayinlanan` listesine {tarih, tip, konu, video_id} ekle.
6. Hepsi bitince `git rm -r gecici` (başarıyla yüklenenler), yeni `ep_YYYYMMDD.py`, değişen `kit.py` ve `durum.json` dosyalarını `uretim/` altına kopyalayıp commit + push et (araç takımı kalıcı olsun).

## 6. Rapor (SendUserMessage + mümkünse push bildirimi, Türkçe, kısa)
Kaç uzun/short yüklendi ve hangi saatlerde yayınlanacak, atlanan veya hatalı olan, kota/yükleme sorunu, "ses ve telaffuz dinlenmedi" notu, tek satır. Yüklenen videoların linklerini ekle (https://youtu.be/<id>).

## Yasaklar
Kanal ayarlarını, adını, açıklamasını, profil/banner görsellerini değiştirme. Yorum yazma/yanıtlama, video silme, ücretli bir şey başlatma yok. Kullanıcının başka hesaplarına dokunma. Bu görev dışında bir şey yayınlama. Bir şey beklenmedik veya riskli görünüyorsa durup raporda söyle.

## Büyüme kuralları (30 Ara 2026 verisi: 28 günde ~12 bin izlenme, 300 bin gösterim, TO %3,2, ortalama izlenme 0:34)
- İlk 3 saniyede konu ekranda olsun ve bir soru/oyun başlasın; uzun selamlama ve jenerik yok. Videonun en renkli/hareketli anı en başa.
- İlk 30 saniyede en az 2 sahne değişimi ve izleyicinin cevaplayacağı 1 soru.
- Kapak: tek büyük karakter/nesne, en fazla 2-3 büyük kelime.
- Kalıp tekrarı yapma (YouTube "inauthentic content" riski): her videoda farklı düzen, küçük bir hikâye ve farklı oyun.
- Haftada en çok 1-2 derleme (20-40 dk); aynı derlemeyi tekrar yükleme.
- Çocuklara özel videolarda bitiş ekranı ve kart yok; bunlara güvenme.
