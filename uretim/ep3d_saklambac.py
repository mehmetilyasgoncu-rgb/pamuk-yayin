"""29 Aralik - 3D bolum: Saklambac (Pamuk + Tospik). Yer kavramlari (arkasinda, yaninda, icinde, altinda, ustunde), 1-5 sayma, quiz, tekerleme. Goruntu: k3d/bolum_saklambac.js"""
import sys; sys.path.insert(0, '/home/claude/pamuk-yayin/uretim')
from k3d import Scene3D
JS = "bolum_saklambac"
S = [
 Scene3D(["Merhaba! Ben Pamuk.", "Bugün Tospik'le saklambaç oynayacağız!", "Ben sayacağım, Tospik saklanacak. Haydi başlayalım!"], "s0", gaps=[.5, .7, .6], tail=1.0),
 Scene3D(["Önce ben sayacağım. Tospik saklanacak!", "Gözlerimi kapatıyorum. Sen de benimle say!", "Bir.", "İki.", "Üç.", "Dört.", "Beş.", "Saklanan saklanana! Geliyorum!"], "s1",
         sfx=[(2, "pop"), (3, "pop"), (4, "pop"), (5, "pop"), (6, "pop"), (7, "boing")], gaps=[.7, .9, .8, .8, .8, .8, .8, .5], tail=1.3),
 Scene3D(["Tospik nerede acaba?", "Çalının arkasına bakalım!", "Buldum! Tospik çalının arkasında!", "Arkasında!"], "s2", sfx=[(2, "ding")], gaps=[.8, .7, .6, .5], tail=1.3),
 Scene3D(["Bir daha oynayalım! Tospik nerede?", "Kayanın yanına bakalım!", "Buldum! Tospik kayanın yanında!", "Yanında!"], "s3", sfx=[(2, "ding")], gaps=[.8, .7, .6, .5], tail=1.3),
 Scene3D(["Bir daha! Bu sefer nerede?", "Kutunun içine bakalım!", "Buldum! Tospik kutunun içinde!", "İçinde!"], "s4", sfx=[(2, "ding")], gaps=[.8, .7, .6, .5], tail=1.3),
 Scene3D(["Haydi, bir daha! Tospik nerede?", "Bankın altına bakalım!", "Buldum! Tospik bankın altında!", "Altında!"], "s5", sfx=[(2, "ding")], gaps=[.8, .7, .6, .5], tail=1.3),
 Scene3D(["Son kez oynayalım! Tospik nerede?", "Büyük kayanın üstüne bakalım!", "Buldum! Tospik kayanın üstünde!", "Üstünde!"], "s6", sfx=[(2, "ding")], gaps=[.8, .7, .6, .5], tail=1.3),
 Scene3D(["Soru zamanı!", "Bak, Tospik burada! Tospik nerede saklandı?", "Evet! Tospik kutunun içinde saklandı!", "Aferin sana!"], "s7", sfx=[(2, "ding")], gaps=[.6, 2.8, .8, .6], lead=.6, tail=1.4),
 Scene3D(["Haydi, saklambaç tekerlemesini söyleyelim!", "Saklambaç saklambaç, bir iki üç dört beş.", "Çalının arkası, kayanın yanı.", "Kutunun içi, bankın altı.", "Kayanın üstü! Tospik nerede? Burada!"], "s8", gaps=[.8, .6, .6, .6, .6], tail=1.5),
 Scene3D(["Bugün saklambaç oynadık.", "Arkasında, yanında, içinde, altında, üstünde.", "Hepsini öğrendik. Aferin bize!", "Hoşça kalın!"], "s9", gaps=[.7, .8, .7, .5], tail=2.2),
]
EPISODES = [("20261229_3d1_saklambac", S, 1280, 720, 291201)]
