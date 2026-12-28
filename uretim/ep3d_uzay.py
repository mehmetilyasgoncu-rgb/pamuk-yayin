"""28 Aralik - 3D bolum: Uzaya Yolculuk (Pamuk + Tospik). Geri sayim, yildiz sayma (7), Ay, Gunes, gezegenler, en buyuk/en kucuk quiz, uzay tekerlemesi, eve donus ve uyku. Goruntu: k3d/bolum_uzay.js"""
import sys; sys.path.insert(0, '/home/claude/pamuk-yayin/uretim')
from k3d import Scene3D
JS = "bolum_uzay"
n = lambda a: [(i, "pop") for i in a]
S = [
 Scene3D(["Merhaba! Ben Pamuk.", "Bugün roketle uzaya yolculuk yapacağız!", "Tospik de bizimle geliyor. Haydi, hazırlanalım!"], "s0", gaps=[.5, .7, .6], tail=1.0),
 Scene3D(["Önce geri sayım yapalım!", "On.", "Dokuz.", "Sekiz.", "Yedi.", "Altı.", "Beş.", "Dört.", "Üç.", "İki.", "Bir.", "Kalkış!"], "s1",
         sfx=n(range(1, 11)) + [(11, "ding")], gaps=[.6] + [.7] * 10 + [.4], lead=.6, tail=3.0),
 Scene3D(["Vay canına! Uzaya çıktık!", "Her yer yıldız dolu. Haydi, parlak yıldızları sayalım!", "Bir.", "İki.", "Üç.", "Dört.", "Beş.", "Altı.", "Yedi.", "Yedi yıldız var!"], "s2",
         sfx=n(range(2, 9)) + [(9, "ding")], gaps=[.7, .9] + [.75] * 7 + [.5], tail=1.4),
 Scene3D(["İşte Ay! Ay gri renkte ve çukurlarla dolu.", "Bu çukurlara krater denir.", "Ay'da çok hafifiz. Bak, çok yükseğe zıplayabiliriz!", "Hop! Hop! Hop!", "Çok eğlenceli! Gökyüzünde de mavi Dünya görünüyor."], "s3",
         sfx=[(3, "boing")], gaps=[.8, .9, .9, .5, .6], tail=1.4),
 Scene3D(["Şimdi Güneş'e bakalım. Güneş sarı ve çok büyük.", "Güneş bir yıldızdır. Bize ışık ve sıcaklık verir.", "Ama çok yaklaşmayalım. Güneş çok sıcak!"], "s4", sfx=[(1, "ding")], gaps=[.9, .9, .6], tail=1.4),
 Scene3D(["Şimdi gezegenleri görelim. Hazır mısın?", "Bir. Mavi gezegen Dünya. Bizim evimiz!", "İki. Kırmızı gezegen Mars.", "Üç. Turuncu çizgili gezegen Jüpiter.", "Dört. Halkalı gezegen Satürn.", "Dört gezegen saydık!"], "s5",
         sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "ding")], gaps=[.8, 1.0, .9, .9, .9, .5], tail=1.4),
 Scene3D(["Gezegenlerin hepsi aynı büyüklükte değil.", "Soru zamanı! Hangisi en büyük gezegen?", "Evet! Jüpiter en büyük gezegen!", "Peki hangisi en küçük?", "Doğru! Mars en küçük gezegen."], "s6",
         sfx=[(2, "ding"), (4, "ding")], gaps=[.8, 2.8, .8, 2.6, .6], lead=.6, tail=1.4),
 Scene3D(["Haydi, uzay tekerlemesini söyleyelim!", "Roket roket uçuyor, yıldızlara varıyor.", "Ay'a hop hop zıpla, Güneş'e el salla.", "Gezegenler dönüyor, dönüyor, dönüyor.", "Pamuk ve Tospik, gökyüzünde gülüyor."], "s7",
         gaps=[.8, .6, .6, .7, .6], tail=1.4),
 Scene3D(["Uzayda çok eğlendik. Ama artık yorulduk.", "Eve dönme vakti!", "Güle güle, yıldızlar!", "Bak, mavi Dünya'ya geliyoruz!"], "s8", gaps=[.8, .7, .8, .7], tail=1.2),
 Scene3D(["İşte evimiz! Bugün uzayda çok şey öğrendik.", "Güneş bir yıldız. Ay'da zıpladık. Gezegenleri saydık.", "Şimdi uyku vakti. İyi geceler, yıldızlar!"], "s9", gaps=[.9, .9, .7], tail=2.6),
]
EPISODES = [("20261228_3d1_uzay", S, 1280, 720, 281202)]
