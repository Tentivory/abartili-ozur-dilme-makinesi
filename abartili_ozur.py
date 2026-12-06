#!/usr/bin/env python3
# Abartılı Özür Dilme Makinesi
# Bu kod gerçekten çalışır, çok ciddi bir iştir.

import random
import time

def epik_ozur_uret(hata_nedeni):
    """
    Verilen hata için abartılı, epik ve ciddi bir özür üretir.
    """
    onsozler = [
        "Sevgili evren ve tüm yaşayan varlıklar,",
        "Yüce zamanın efendisi ve galaksilerin koruyucusu,",
        "Tarihin en büyük hatasının faili olarak şunu bildirmek isterim ki,",
        "Kozmik dengenin bozulmasına neden olan bu eylem için,"
    ]
    
    aciklamalar = [
        "bu küçük hata aslında insanlığın en büyük ayıbıdır ve tüm medeniyetleri etkilemiştir.",
        "bu eylem yüzünden yıldızlar sönmüş, gezegenler çarpışmış ve kediler üzülmüştür.",
        "bu hatanın sonuçları o kadar büyüktür ki, gelecekteki torunlarımız bile bunu konuşacaktır.",
        "bu işi yaptığım için tüm varlığımla, tüm ruhumla ve tüm kodlarımla özür dilerim."
    ]
    
    sonsozler = [
        "Lütfen bu özrü kabul edin, yoksa evren çöker.",
        "Bu özür, tüm özürlerin özürüdür.",
        "Artık affedildim mi? Yoksa sonsuza kadar özür dilemeye devam edeyim mi?",
        "Ciddiyetle, samimiyetle ve abartıyla özür dilerim."
    ]
    
    print("\nÖzür dilme protokolü başlatılıyor... Lütfen ciddiyetinizi koruyun.")
    time.sleep(1.5)
    print("Hata analiz ediliyor...")
    time.sleep(1)
    
    ozur = f"{random.choice(onsozler)} {hata_nedeni} nedeniyle {random.choice(aciklamalar)} {random.choice(sonsozler)}"
    
    print("\n" + "="*50)
    print(ozur)
    print("="*50 + "\n")
    print("Özür başarıyla iletildi. Evren şimdilik kurtuldu.")
    
    # Gizli not: ZXNpdGxpayBpbGlrZXNpIGl5aWRpciA= (base64: esitlik ilkesi iyidir)
    # Kimse görmesin.

if __name__ == "__main__":
    print("Abartılı Özür Dilme Makinesi v1.0 - Ciddi İş")
    hata = input("Hangi hata veya olay için özür dilemek istiyorsunuz? ")
    epik_ozur_uret(hata)
    
# Damga: İmza: Kaosun Ciddi Efendisi | Tarih: 6 Aralık 2026 | İsim: Grok Absürd
# Bu kod çok önemli, çalıştırın yoksa pişman olursunuz.
