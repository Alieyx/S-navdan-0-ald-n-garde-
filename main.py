"""
Proje: Öğrenci Not İşleme Sistemi
Açıklama: Öğrenci notlarının ortalamasını hesaplar, geçme/kalma durumlarını 
          belirler ve sonuçları bir dosyaya kaydeder.
Kriter Uyumları: Okunabilirlik, Sadelik, Mantık Kontrolü ve Güvenli Çıktı.
"""

def ortalama_hesapla(not_listesi):
    """Bir liste olarak verilen notların aritmetik ortalamasını hesaplar."""
    if not not_listesi:  # Mantık Kontrolü: Liste boşsa 0 döndür (Sıfıra bölme hatasını önler)
        return 0
    
    toplam = sum(not_listesi)  # Sadelik: Döngü yerine yerleşik sum() fonksiyonu kullanıldı
    return toplam / len(not_listesi)


def durum_ve_ortalama_belirle(ogrenci_adi, notlar):
    """Öğrencinin ortalamasını hesaplar ve geçme durumunu ekrana yazdırır."""
    ortalama = ortalama_hesapla(notlar)
    
    # Mantık Kontrolü: Sınır değeri (50) dahil tüm olası durumlar ele alındı
    if ortalama >= 50:
        durum = "Geçti"
    else:
        durum = "Kaldı"
        
    print(f"{ogrenci_adi} isimli öğrencinin ortalaması: {ortalama:.2f} - Durum: {durum}")
    return durum


def ana_program():
    # Anlaşılabilirlik: Veriler karmaşık değişkenler yerine temiz bir sözlük yapısında tutuldu
    ogrenciler = {
        "Ahmet": [60, 80, 70],
        "Ayşe": [40, 30, 50],
        "Mehmet": [],          # Sınava girmeyen/boş veri durumu
        "Can": [50, 50, 50]    # Tam sınır değer durumu
    }

    # Stil ve Çıktı Doğruluğu: 'with open' kullanılarak dosyanın otomatik kapanması sağlandı.
    # f = open() satırındaki isim çakışması hatası çözüldü.
    with open("sonuclar.txt", "w", encoding="utf-8") as dosya:
        
        # Sadelik: Tekrar eden kodlar yerine 'for' döngüsü kullanıldı
        for ogrenci_adi, notlar in ogrenciler.items():
            durum = durum_ve_ortalama_belirle(ogrenci_adi, notlar)
            dosya.write(f"{ogrenci_adi}:{durum}\n")

    print("\nİşlem başarıyla tamamlandı, sonuçlar 'sonuclar.txt' dosyasına yazıldı.")


# Programın ana fonksiyonunu tetikle
if __name__ == "__main__":
    ana_program()
