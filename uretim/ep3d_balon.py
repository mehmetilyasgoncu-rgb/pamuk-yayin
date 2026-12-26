"""26 Aralik - 3D bolum 1: Balonlarla sayalim (1-5) ve renkler. Goruntu: k3d/bolum_balon.js"""
import sys; sys.path.insert(0, '/home/claude/pamuk-yayin/uretim')
from k3d import Scene3D
JS = "bolum_balon"
S = [
 Scene3D(["Merhaba! Ben Pamuk.", "Bugün balonlarla sayı sayacağız!", "Hazır mısın? Haydi başlayalım!"], "s0", tail=1.2),
 Scene3D(["Önce kırmızı balonumuza bakalım.", "Bir.", "Bir tane kırmızı balon var!"], "s1", sfx=[(1, "pop")], gaps=[.5, .9, .5]),
 Scene3D(["Şimdi mavi balonlar geldi.", "Bir.", "İki.", "İki tane mavi balon var!"], "s2", sfx=[(1, "pop"), (2, "pop")], gaps=[.5, .8, .8, .5]),
 Scene3D(["Sıra sarı balonlarda.", "Bir.", "İki.", "Üç.", "Üç tane sarı balon var!"], "s3", sfx=[(1, "pop"), (2, "pop"), (3, "pop")], gaps=[.5, .7, .7, .7, .5]),
 Scene3D(["Bu sefer yeşil balonlar!", "Bir.", "İki.", "Üç.", "Dört.", "Dört tane yeşil balon var!"], "s4", sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop")], gaps=[.5, .7, .7, .7, .7, .5]),
 Scene3D(["Son olarak pembe balonlar!", "Bir.", "İki.", "Üç.", "Dört.", "Beş.", "Beş tane pembe balon var!"], "s5", sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "pop")], gaps=[.5, .7, .7, .7, .7, .7, .5]),
 Scene3D(["Şimdi hepsini birlikte sayalım!", "Kırmızı balon, bir.", "Mavi balonlar, iki.", "Sarı balonlar, üç.", "Yeşil balonlar, dört.", "Pembe balonlar, beş.", "Harikasın!"], "s6", sfx=[(i, "ding") for i in range(1, 6)], gaps=[.6, .8, .8, .8, .8, .8, .5], tail=1.2),
 Scene3D(["Soru zamanı! Kaç tane sarı balon vardı?", "Evet! Üç tane sarı balon vardı.", "Peki kaç tane pembe balon vardı?", "Doğru! Beş tane pembe balon vardı."], "s7", sfx=[(1, "ding"), (3, "ding")], gaps=[2.2, .8, 2.2, .6], lead=0.6, tail=1.2),
 Scene3D(["Haydi balon şarkısı söyleyelim!", "Bir kırmızı balon, hop hop hop!", "İki mavi balon, hop hop hop!", "Üç sarı balon, hop hop hop!", "Dört yeşil, beş pembe, hop hop hop!"], "s8", gaps=[.6, .5, .5, .5, .8], tail=1.4),
 Scene3D(["Balonlarla saymak çok güzel.", "Yeni maceralarda görüşürüz. Hoşça kal!"], "s9", tail=2.2, gaps=[.8, .6]),
]
EPISODES = [("20261226_3d1_balon", S, 1280, 720, 29)]
