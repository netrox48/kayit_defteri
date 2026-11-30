def siparis_ekle(siparis_listesi, urun, tarih, adet, tutar):
    """Yeni siparişi sözlük olarak oluşturur ve listeye ekler."""
    yeni_siparis = {
        "urun": urun,
        "tarih": tarih,
        "adet": adet,
        "tutar": tutar
    }
    siparis_listesi.append(yeni_siparis)
    return yeni_siparis


def siparisleri_listele(siparis_listesi):
    """Listedeki tüm sipariş kayıtlarını düzenli biçimde ekrana yazdırır."""
    if not siparis_listesi:
        print("\nHenüz kayıtlı sipariş bulunmuyor.")
        return 0

    print("\n--- KAFE SİPARİŞ KAYIT LİSTESİ ---")
    for i, siparis in enumerate(siparis_listesi, start=1):
        print(
            f"{i}. Ürün: {siparis['urun']} | Tarih: {siparis['tarih']} | "
            f"Adet: {siparis['adet']} | Tutar: {siparis['tutar']:.2f} TL"
        )
    return len(siparis_listesi)


def tarihe_gore_ara(siparis_listesi, baslangic_tarihi):
    """Girilen tarihten (YYYY-AA-GG) sonraki veya eşit siparişleri döndürür."""
    return [
        siparis for siparis in siparis_listesi
        if siparis["tarih"] >= baslangic_tarihi
    ]


def ciro_ozeti_hesapla(siparis_listesi):
    """Siparişlerin toplam, ortalama ve en yüksek tutarını hesaplar."""
    if not siparis_listesi:
        return None

    tutarlar = [siparis["tutar"] for siparis in siparis_listesi]
    return {
        "toplam": sum(tutarlar),
        "ortalama": sum(tutarlar) / len(tutarlar),
        "en_yuksek": max(tutarlar)
    }


def menu_calistir():
    """Kullanıcı çıkış yapana kadar çalışan ana menü döngüsü."""
    siparisler = [
        {"urun": "Filtre Kahve", "tarih": "2026-11-12", "adet": 2, "tutar": 180.0},
        {"urun": "Cheesecake", "tarih": "2026-11-19", "adet": 1, "tutar": 145.0},
        {"urun": "Latte", "tarih": "2026-11-26", "adet": 3, "tutar": 330.0}
    ]

    while True:
        print("\n=== KAFE SİPARİŞ KAYIT DEFTERİ ===")
        print("1. Yeni Sipariş Ekle")
        print("2. Tüm Siparişleri Listele")
        print("3. Tarihe Göre Sipariş Ara")
        print("4. Ciro Özeti Göster")
        print("5. Çıkış")

        secim = input("Seçiminiz (1-5): ").strip()

        if secim == "1":
            urun = input("Ürün Adı: ").strip()
            tarih = input("Tarih (YYYY-AA-GG): ").strip()
            try:
                adet = int(input("Adet: ").strip())
                tutar = float(input("Toplam Tutar (TL): ").strip())
                if adet <= 0 or tutar < 0:
                    print("Hata: Adet ve tutar pozitif olmalıdır.")
                    continue
                eklenen = siparis_ekle(siparisler, urun, tarih, adet, tutar)
                print(f"Sipariş eklendi: {eklenen['urun']} ({eklenen['tutar']:.2f} TL)")
            except ValueError:
                print("Hata: Adet tam sayı, tutar sayısal olmalıdır.")

        elif secim == "2":
            siparisleri_listele(siparisler)

        elif secim == "3":
            aranan_tarih = input("Başlangıç tarihi (YYYY-AA-GG): ").strip()
            bulunanlar = tarihe_gore_ara(siparisler, aranan_tarih)
            if not bulunanlar:
                print(f"{aranan_tarih} ve sonrasında sipariş bulunamadı.")
            else:
                print(f"\n--- {aranan_tarih} VE SONRASI SİPARİŞLER ---")
                siparisleri_listele(bulunanlar)

        elif secim == "4":
            ozet = ciro_ozeti_hesapla(siparisler)
            if ozet is None:
                print("Özet hesaplamak için kayıtlı sipariş yok.")
            else:
                print("\n--- SİPARİŞ CİRO ÖZETİ ---")
                print(f"Toplam Ciro    : {ozet['toplam']:.2f} TL")
                print(f"Ortalama Tutar : {ozet['ortalama']:.2f} TL")
                print(f"En Yüksek Tutar: {ozet['en_yuksek']:.2f} TL")

        elif secim == "5":
            print("Program kapatılıyor...")
            break

        else:
            print("Hatalı giriş! Lütfen 1 ile 5 arasında bir sayı girin.")


if __name__ == "__main__":
    try:
        menu_calistir()
    except Exception as hata:
        print(f"\nBeklenmeyen hata: {hata}")
    input("\nPencereyi kapatmak için Enter'a basın...")
