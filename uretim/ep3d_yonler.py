"""30 Aralik - 3D uzun bolum: Sag ve Sol, Hazine Haritasi (Pamuk + Tospik).
Akis: kanca (sag el / sol el) -> sen de yap (el kaldir, zipla) -> kus bakisi harita -> yolculuk (ileri, sag, sol, ileri) -> hazine -> 2 quiz -> tekerleme -> veda.
Goruntu: k3d/bolum_yonler.js. Kamera hep Pamuk'un arkasinda: Pamuk'un sagi = ekranin sagi."""
import sys; sys.path.insert(0, '/home/claude/pamuk-yayin/uretim'); sys.path.insert(0, '/home/claude/scripts')
from k3d import Scene3D
JS = "bolum_yonler"
S = [
 # 0) kanca: ilk 3 sn'de soru + oyun
 Scene3D(["Hangisi sağ?", "Bu benim sağ elim!", "Hangisi sol?", "Bu da benim sol elim!", "Merhaba, ben Pamuk!", "Bugün sağı ve solu öğreneceğiz."], "s0",
         gaps=[.5, 1.0, .5, 1.0, .3, .4], lead=.15, tail=.8, sfx=[(1, "ding"), (3, "ding")]),
 # 1a) sen de yap: sag el, sol el
 Scene3D(["Şimdi sen de yap! Sağ elini kaldır!", "Aferin! Şimdi sol elini kaldır!"], "s1a",
         gaps=[2.4, 2.2], lead=.4, tail=.5, sfx=[(1, "ding")]),
 # 1b) zipla: saga, sola (yeni manzara, farkli kamera)
 Scene3D(["Harika! Şimdi sağa zıpla!", "Hop!", "Şimdi sola zıpla!", "Hop!", "Çok iyi! Sağı da solu da biliyorsun."], "s1b",
         gaps=[.5, 1.0, .5, 1.0, .4], lead=.4, tail=.8, sfx=[(1, "boing"), (3, "boing"), (4, "ding")]),
 # 2) kus bakisi harita
 Scene3D(["Bak, Tospik'in hazine haritası!", "Önce ileri yürüyeceğiz.", "Sonra sağa döneceğiz.", "Sonra sola döneceğiz.", "Sonunda hazineyi bulacağız!"], "s2",
         gaps=[.8, .7, .7, .7, .4], lead=.4, tail=1.0, sfx=[(1, "pop"), (2, "pop"), (3, "pop"), (4, "ding")]),
 # 3) yolculuk 1: ileri, sagda tabela, saga don
 Scene3D(["Haydi yola çıkalım! İleri yürüyoruz.", "Tabelaya geldik.", "Ok sağı gösteriyor!", "Sağa dön!", "Aferin! Sağa döndük."], "s3",
         gaps=[.5, .5, .9, 1.3, .4], lead=.3, tail=1.0, sfx=[(2, "ding"), (4, "pop")]),
 # 4) yolculuk 2: kopru, solda tabela, sola don
 Scene3D(["Köprüden geçelim! İleri yürüyoruz.", "Yeni bir tabela!", "Ok sola bakıyor.", "Sola dön!", "Aferin! Sola döndük."], "s4",
         gaps=[.5, .5, .9, 1.3, .4], lead=.3, tail=1.0, sfx=[(2, "ding"), (4, "pop")]),
 # 5) yolculuk 3: ileri, agac, sandik, yildiz say
 Scene3D(["İleri yürüyoruz. İleri, ileri, ileri!", "Bak, büyük ağaç! Sandık orada!", "Bulduk! Hazine sandığı!", "İçinde parlak yıldızlar var. Sayalım!", "Bir.", "İki.", "Üç.", "Üç parlak yıldız! Aferin bize!"], "s5",
         gaps=[.5, .7, .7, .6, .6, .6, .6, .4], lead=.3, tail=1.2, sfx=[(2, "ding"), (4, "pop"), (5, "pop"), (6, "pop"), (7, "ding")]),
 # 6) quiz 1: sandik sagda mi solda mi
 Scene3D(["Soru zamanı!", "Sandık sağda mı, solda mı?", "Pamuk nereye dönmeli?", "Evet! Sandık sağda.", "Pamuk sağa dönmeli!"], "s6",
         gaps=[.5, .5, 3.0, .5, .4], lead=.4, tail=1.2, sfx=[(3, "ding")]),
 # 7) quiz 2: hangi ok sagi gosteriyor
 Scene3D(["Bir soru daha!", "Hangi ok sağı gösteriyor?", "Evet! Bu ok sağı gösteriyor.", "Aferin sana!"], "s7",
         gaps=[.5, 3.2, .5, .4], lead=.4, tail=1.2, sfx=[(2, "ding")]),
 # 8) tekerleme
 Scene3D(["Haydi, sağ sol tekerlemesi!", "Sağ elim, sağ elim, havaya kalk, hop hop hop!", "Sol elim, sol elim, havaya kalk, hop hop hop!", "Sağa dön, sola dön, ileri yürü, hop hop hop!"], "s8",
         gaps=[.7, .6, .6, .5], lead=.4, tail=1.4),
 # 9) veda
 Scene3D(["Bugün sağı ve solu öğrendik.", "Hazine sandığını da bulduk!", "Aferin bize! Hoşça kalın!"], "s9",
         gaps=[.7, .7, .5], lead=.5, tail=2.2, sfx=[(1, "ding")]),
]
EPISODES = [("20261230_3d1_yonler", S, 1280, 720, 20261233)]
