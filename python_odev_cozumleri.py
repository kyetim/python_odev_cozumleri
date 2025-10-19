# Python Fonksiyonlar ve OOP - Ödev Çözümleri
# Öğrenci: [Adınızı buraya yazın]

# ===== FONKSİYON ALIŞTIRMALARI =====

# Soru 1: Asal Sayı Kontrolü
def is_prime(number):
    if number <= 1:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    for i in range(3, int(number**0.5) + 1, 2):
        if number % i == 0:
            return False
    return True

# Soru 2: Palindromik Kelimeleri Bulma
def find_palindromes(word_list):
    palindromes = []
    for word in word_list:
        if word.lower() == word.lower()[::-1]:
            palindromes.append(word)
    return palindromes

# Soru 3: Fibonacci Sayılarını Üreten Fonksiyon
def fibonacci(n):
    if n == 0:
        return []
    elif n == 1:
        return [0]
    
    fib_list = [0, 1]
    for i in range(2, n):
        fib_list.append(fib_list[i-1] + fib_list[i-2])
    
    return fib_list

# Soru 4: İki Listenin Kesişimini Bulma
def intersection(list1, list2):
    return list(set(list1) & set(list2))

# Soru 5: Fonksiyon Sonuçlarını Önbelleğe Alan Dekoratör
def cache_results(func):
    cache = {}
    
    def wrapper(*args):
        if args in cache:
            return cache[args]
        else:
            result = func(*args)
            cache[args] = result
            return result
    
    return wrapper

@cache_results
def slow_fibonacci(n):
    if n < 2:
        return n
    return slow_fibonacci(n-1) + slow_fibonacci(n-2)

# Soru 6: Çoklu Argüman Alan Matematiksel İşlem Fonksiyonu
def calculate(operation, *args):
    if not args:
        return None
    
    if operation == "sum":
        return sum(args)
    elif operation == "product":
        result = 1
        for num in args:
            result *= num
        return result
    elif operation == "average":
        return sum(args) / len(args)
    elif operation == "max":
        return max(args)
    elif operation == "min":
        return min(args)
    else:
        return None

# Soru 7: Metin Analiz Fonksiyonu
import string

def analyze_text(text):
    if not text:
        return {
            "char_count": 0,
            "word_count": 0,
            "sentence_count": 0,
            "most_common_word": None,
            "average_word_length": 0.0
        }
    
    char_count = len(text)
    sentence_count = text.count('.') + text.count('!') + text.count('?')
    
    words = text.split()
    clean_words = []
    for word in words:
        clean_word = word.strip(string.punctuation).lower()
        if clean_word:
            clean_words.append(clean_word)
    
    word_count = len(clean_words)
    
    word_freq = {}
    for word in clean_words:
        word_freq[word] = word_freq.get(word, 0) + 1
    
    most_common_word = max(word_freq, key=word_freq.get) if word_freq else None
    
    total_length = sum(len(word) for word in clean_words)
    average_word_length = round(total_length / word_count, 2) if word_count > 0 else 0.0
    
    return {
        "char_count": char_count,
        "word_count": word_count,
        "sentence_count": sentence_count,
        "most_common_word": most_common_word,
        "average_word_length": average_word_length
    }

# ===== OOP ALIŞTIRMALARI =====

# Soru 8: Banka Hesabı Sınıfı
class BankaHesabi:
    def __init__(self, hesap_sahibi):
        self.hesap_sahibi = hesap_sahibi
        self.bakiye = 0.0
        print(f"Hoş geldiniz, {self.hesap_sahibi}! Hesabınız oluşturuldu.")

    def para_yatir(self, miktar):
        if miktar > 0:
            self.bakiye += miktar
            print(f"{miktar} TL yatırıldı. Yeni bakiye: {self.bakiye} TL")
        else:
            print("Geçersiz miktar. Lütfen pozitif bir değer girin.")

    def para_cek(self, miktar):
        if miktar > 0:
            if self.bakiye >= miktar:
                self.bakiye -= miktar
                print(f"{miktar} TL çekildi. Yeni bakiye: {self.bakiye} TL")
            else:
                print(f"Yetersiz bakiye! Mevcut bakiye: {self.bakiye} TL")
        else:
            print("Geçersiz miktar. Lütfen pozitif bir değer girin.")

    def bakiye_goster(self):
        print(f"Hesap Sahibi: {self.hesap_sahibi}, Mevcut Bakiye: {self.bakiye} TL")

# Soru 9: Öğrenci Not Sistemi
class Ogrenci:
    def __init__(self, ad, soyad):
        self.ad = ad
        self.soyad = soyad
        self.notlar = []
    
    def not_ekle(self, not_degeri):
        if 0 <= not_degeri <= 100:
            self.notlar.append(not_degeri)
        else:
            print("Not 0-100 arasında olmalıdır!")
    
    def ortalama_hesapla(self):
        if not self.notlar:
            return 0
        return round(sum(self.notlar) / len(self.notlar), 2)
    
    def harf_notu(self):
        ortalama = self.ortalama_hesapla()
        
        if ortalama >= 90:
            return "AA"
        elif ortalama >= 80:
            return "BA"
        elif ortalama >= 70:
            return "BB"
        elif ortalama >= 60:
            return "CB"
        elif ortalama >= 50:
            return "CC"
        else:
            return "FF"

# Soru 10: Kütüphane Yönetim Sistemi
class Kitap:
    def __init__(self, baslik, yazar, isbn):
        self.baslik = baslik
        self.yazar = yazar
        self.isbn = isbn
    
    def __str__(self):
        return f"'{self.baslik}' by {self.yazar} (ISBN: {self.isbn})"

class Kutuphane:
    def __init__(self):
        self.kitaplar = []
    
    def kitap_ekle(self, kitap):
        self.kitaplar.append(kitap)
        print(f"{kitap} kütüphaneye eklendi.")
    
    def kitap_ara(self, baslik):
        for kitap in self.kitaplar:
            if kitap.baslik.lower() == baslik.lower():
                return kitap
        return None
    
    def kitap_odunc_ver(self, baslik):
        kitap = self.kitap_ara(baslik)
        
        if kitap:
            self.kitaplar.remove(kitap)
            print(f"'{baslik}' ödünç verildi.")
        else:
            print(f"'{baslik}' kütüphanede bulunamadı.")
    
    def mevcut_kitaplari_goster(self):
        if not self.kitaplar:
            print("Kütüphanede hiç kitap yok.")
        else:
            print("--- Kütüphanedeki Kitaplar ---")
            for kitap in self.kitaplar:
                print(kitap)
            print("-------------------------------")

# Soru 11: Araç Kiralama Sistemi ve Kalıtım
class Arac:
    def __init__(self, marka, model, gunluk_ucret):
        self.marka = marka
        self.model = model
        self.gunluk_ucret = gunluk_ucret
    
    def bilgileri_goster(self):
        print(f"Marka: {self.marka}")
        print(f"Model: {self.model}")
        print(f"Günlük Ücret: {self.gunluk_ucret} TL")

class Otomobil(Arac):
    def __init__(self, marka, model, gunluk_ucret, kapi_sayisi):
        super().__init__(marka, model, gunluk_ucret)
        self.kapi_sayisi = kapi_sayisi
    
    def bilgileri_goster(self):
        super().bilgileri_goster()
        print(f"Kapı Sayısı: {self.kapi_sayisi}")

class Motorsiklet(Arac):
    def __init__(self, marka, model, gunluk_ucret, motor_hacmi):
        super().__init__(marka, model, gunluk_ucret)
        self.motor_hacmi = motor_hacmi
    
    def bilgileri_goster(self):
        super().bilgileri_goster()
        print(f"Motor Hacmi: {self.motor_hacmi} cc")

# Soru 12: E-ticaret Sistemi ve Kalıtım
class Urun:
    def __init__(self, urun_id, isim, fiyat):
        self.urun_id = urun_id
        self.isim = isim
        self.fiyat = fiyat
    
    def bilgileri_goster(self):
        print(f"Ürün ID: {self.urun_id}")
        print(f"İsim: {self.isim}")
        print(f"Fiyat: {self.fiyat} TL")

class ElektronikUrun(Urun):
    def __init__(self, urun_id, isim, fiyat, garanti_suresi):
        super().__init__(urun_id, isim, fiyat)
        self.garanti_suresi = garanti_suresi
    
    def bilgileri_goster(self):
        super().bilgileri_goster()
        print(f"Garanti Süresi: {self.garanti_suresi} yıl")

class GiyimUrunu(Urun):
    def __init__(self, urun_id, isim, fiyat, beden, renk):
        super().__init__(urun_id, isim, fiyat)
        self.beden = beden
        self.renk = renk
    
    def bilgileri_goster(self):
        super().bilgileri_goster()
        print(f"Beden: {self.beden}")
        print(f"Renk: {self.renk}")

# Soru 13: Dikdörtgen Sınıfı ve @property
class Dikdortgen:
    def __init__(self, genislik, yukseklik):
        self._genislik = genislik
        self._yukseklik = yukseklik
    
    @property
    def genislik(self):
        return self._genislik
    
    @genislik.setter
    def genislik(self, deger):
        if deger <= 0:
            raise ValueError("Genişlik pozitif olmalıdır!")
        self._genislik = deger
    
    @property
    def yukseklik(self):
        return self._yukseklik
    
    @yukseklik.setter
    def yukseklik(self, deger):
        if deger <= 0:
            raise ValueError("Yükseklik pozitif olmalıdır!")
        self._yukseklik = deger
    
    @property
    def alan(self):
        return self._genislik * self._yukseklik
    
    @property
    def cevre(self):
        return 2 * (self._genislik + self._yukseklik)

# Soru 14: Çalışan Yönetim Sistemi ve Çok Biçimlilik
class Calisan:
    def __init__(self, ad, soyad, calisan_id):
        self.ad = ad
        self.soyad = soyad
        self.calisan_id = calisan_id
    
    def maas_hesapla(self):
        raise NotImplementedError("Bu metot alt sınıfta tanımlanmalıdır!")

class TamZamanli(Calisan):
    def __init__(self, ad, soyad, calisan_id, aylik_maas):
        super().__init__(ad, soyad, calisan_id)
        self.aylik_maas = aylik_maas
    
    def maas_hesapla(self):
        return self.aylik_maas

class YariZamanli(Calisan):
    def __init__(self, ad, soyad, calisan_id, saat_ucreti, calisilan_saat):
        super().__init__(ad, soyad, calisan_id)
        self.saat_ucreti = saat_ucreti
        self.calisilan_saat = calisilan_saat
    
    def maas_hesapla(self):
        return self.saat_ucreti * self.calisilan_saat

def toplam_maas_hesapla(calisanlar):
    toplam = 0
    for calisan in calisanlar:
        toplam += calisan.maas_hesapla()
    return toplam

# ===== TEST ÖRNEKLERİ =====

if __name__ == "__main__":
    print("=== FONKSİYON TESTLERİ ===\n")
    
    # Test 1: Asal sayı kontrolü
    print("1. Asal Sayı Kontrolü:")
    print(f"is_prime(7) = {is_prime(7)}")
    print(f"is_prime(10) = {is_prime(10)}")
    print(f"is_prime(1) = {is_prime(1)}")
    print(f"is_prime(97) = {is_prime(97)}\n")
    
    # Test 2: Palindrom bulma
    print("2. Palindrom Bulma:")
    print(f"find_palindromes(['level', 'python', 'radar', 'kayak', 'hello']) = {find_palindromes(['level', 'python', 'radar', 'kayak', 'hello'])}\n")
    
    # Test 3: Fibonacci
    print("3. Fibonacci:")
    print(f"fibonacci(5) = {fibonacci(5)}")
    print(f"fibonacci(8) = {fibonacci(8)}\n")
    
    # Test 4: Kesişim
    print("4. Kesişim:")
    print(f"intersection([1, 2, 3, 4], [3, 4, 5, 6]) = {intersection([1, 2, 3, 4], [3, 4, 5, 6])}\n")
    
    # Test 5: Önbellekleme
    print("5. Önbellekleme:")
    print(f"slow_fibonacci(10) = {slow_fibonacci(10)}")
    print(f"slow_fibonacci(10) = {slow_fibonacci(10)} (tekrar)\n")
    
    # Test 6: Matematik işlemleri
    print("6. Matematik İşlemleri:")
    print(f"calculate('sum', 1, 2, 3, 4) = {calculate('sum', 1, 2, 3, 4)}")
    print(f"calculate('product', 2, 3, 4) = {calculate('product', 2, 3, 4)}")
    print(f"calculate('average', 10, 20, 30) = {calculate('average', 10, 20, 30)}\n")
    
    # Test 7: Metin analizi
    print("7. Metin Analizi:")
    result = analyze_text("Hello world! Hello Python. Python is great.")
    print(f"Metin analizi sonucu: {result}\n")
    
    print("=== OOP TESTLERİ ===\n")
    
    # Test 8: Banka hesabı
    print("8. Banka Hesabı:")
    hesap = BankaHesabi("Ali Veli")
    hesap.para_yatir(1000)
    hesap.para_cek(500)
    hesap.para_cek(600)
    hesap.bakiye_goster()
    print()
    
    # Test 9: Öğrenci not sistemi
    print("9. Öğrenci Not Sistemi:")
    ogrenci = Ogrenci("Ayşe", "Yılmaz")
    ogrenci.not_ekle(85)
    ogrenci.not_ekle(90)
    ogrenci.not_ekle(78)
    print(f"Ortalama: {ogrenci.ortalama_hesapla()}")
    print(f"Harf Notu: {ogrenci.harf_notu()}\n")
    
    # Test 10: Kütüphane sistemi
    print("10. Kütüphane Sistemi:")
    kitap1 = Kitap("Sefiller", "Victor Hugo", "978-1234567890")
    kitap2 = Kitap("1984", "George Orwell", "978-0987654321")
    
    kutuphane = Kutuphane()
    kutuphane.kitap_ekle(kitap1)
    kutuphane.kitap_ekle(kitap2)
    kutuphane.mevcut_kitaplari_goster()
    kutuphane.kitap_odunc_ver("Sefiller")
    kutuphane.mevcut_kitaplari_goster()
    print()
    
    # Test 11: Araç kiralama
    print("11. Araç Kiralama:")
    print("--- Otomobil ---")
    oto = Otomobil("Toyota", "Corolla", 500, 4)
    oto.bilgileri_goster()
    
    print("\n--- Motorsiklet ---")
    motor = Motorsiklet("Yamaha", "R1", 800, 1000)
    motor.bilgileri_goster()
    print()
    
    # Test 12: E-ticaret sistemi
    print("12. E-ticaret Sistemi:")
    print("--- Elektronik Ürün ---")
    laptop = ElektronikUrun(1, "Laptop", 15000, 2)
    laptop.bilgileri_goster()
    
    print("\n--- Giyim Ürünü ---")
    tshirt = GiyimUrunu(2, "T-Shirt", 250, "M", "Mavi")
    tshirt.bilgileri_goster()
    print()
    
    # Test 13: Dikdörtgen
    print("13. Dikdörtgen:")
    dikdortgen = Dikdortgen(5, 10)
    print(f"Alan: {dikdortgen.alan}")
    print(f"Çevre: {dikdortgen.cevre}")
    
    dikdortgen.genislik = 8
    print(f"Yeni Alan: {dikdortgen.alan}")
    print()
    
    # Test 14: Çalışan yönetimi
    print("14. Çalışan Yönetimi:")
    calisan1 = TamZamanli("Ali", "Veli", 1001, 10000)
    calisan2 = YariZamanli("Ayşe", "Demir", 1002, 50, 80)
    
    print(f"{calisan1.ad} {calisan1.soyad} - Maaş: {calisan1.maas_hesapla()} TL")
    print(f"{calisan2.ad} {calisan2.soyad} - Maaş: {calisan2.maas_hesapla()} TL")
    
    calisanlar = [calisan1, calisan2]
    print(f"Toplam Maaş: {toplam_maas_hesapla(calisanlar)} TL")
