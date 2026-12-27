"""27 Aralik - 3D bolum: Gece ve Gunduz (Pamuk + Tospik). Goruntu: k3d/bolum_gece.js"""
import sys; sys.path.insert(0, '/home/claude/pamuk-yayin/uretim')
from k3d import Scene3D
JS = "bolum_gece"
S = [
 Scene3D(["Merhaba! Ben Pamuk.", "Bugün gece ve gündüzü öğreneceğiz!", "Hazır mısın? Haydi başlayalım!"], "s0", tail=1.2),
 Scene3D(["Bak, şimdi gündüz.", "Gökyüzünde güneş var.", "Güneş bize ışık ve sıcaklık verir.", "Gündüz her yer aydınlıktır."], "s1", sfx=[(1, "ding")], gaps=[.5, .8, .7, .6], tail=1.0),
 Scene3D(["Gündüz oyun oynarız.", "Koşarız, zıplarız ve top oynarız.", "Tospik de bizimle oynuyor. Çok eğleniyoruz!"], "s2", gaps=[.5, .7, .6], tail=1.2),
 Scene3D(["Akşam oldu. Güneş yavaş yavaş batıyor.", "Gökyüzü turuncu ve mor oldu.", "Ooh! Pamuk çok yoruldu. Uyku vakti yaklaşıyor."], "s3", gaps=[.8, .8, .6], tail=1.6),
 Scene3D(["Şimdi gece oldu.", "Gökyüzünde ay var.", "Ay gece bize hafif bir ışık verir.", "Gece her yer karanlık ve sessizdir."], "s4", sfx=[(1, "ding")], gaps=[.7, .9, .7, .6], tail=1.2),
 Scene3D(["Bak, gökyüzünde yıldızlar da var. Haydi sayalım!", "Bir.", "İki.", "Üç.", "Dört.", "Beş.", "Beş tane yıldız var!"], "s5",
         sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "pop"), (5, "pop"), (6, "ding")], gaps=[.6, .8, .8, .8, .8, .8, .5], tail=1.2),
 Scene3D(["Soru zamanı! Gündüz gökyüzünde ne var?", "Evet! Gündüz gökyüzünde güneş var.", "Peki gece gökyüzünde ne var?", "Doğru! Gece gökyüzünde ay ve yıldızlar var."], "s6",
         sfx=[(1, "ding"), (3, "ding")], gaps=[2.4, .8, 2.4, .6], lead=.6, tail=1.4),
 Scene3D(["Şimdi birlikte hatırlayalım.", "Gündüz güneş var ve biz oyun oynarız.", "Gece ay ve yıldızlar var ve biz uyuruz."], "s7", gaps=[.9, 1.0, .6], tail=1.6),
 Scene3D(["Haydi, uyku tekerlemesi söyleyelim!", "Güneş battı, ay doğdu, sessiz sessiz sessiz.", "Yıldızlar yandı, ışıl ışıl ışıl.", "Gözlerimiz kapandı, uykumuz geldi.", "İyi geceler Tospik, iyi geceler herkese!"], "s8",
         gaps=[.8, .6, .6, .8, .6], tail=1.2),
 Scene3D(["Gündüz de gece de çok güzel.", "Yeni maceralarda görüşürüz. İyi geceler!"], "s9", tail=2.4, gaps=[.9, .6]),
]
EPISODES = [("20261227_3d2_gece", S, 1280, 720, 78)]
