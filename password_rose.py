kullanicilar = {}
ozel_karakterler = {'!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '=', '+', '?'}

def parola_gucunu_analiz_et(parola):
    """
    Girilen parolayı güvenlik kurallarına göre analiz eder.
    Güçlü ise True, zayıf ise False döndürür.
    """
    if len(parola) < 8:
        print("❌ Hata: Parola en az 8 karakter olmalıdır.")
        return False
    kucuk_harf_var_mi = False
    buyuk_harf_var_mi = False
    rakam_var_mi = False
    ozel_karakter_var_mi = False
    
    
    for harf in parola:
        if harf.islower() :
            kucuk_harf_var_mi = True
        elif harf.isupper(): 
            buyuk_harf_var_mi = True
        elif harf.isdigit(): 
            rakam_var_mi = True
        elif harf in ozel_karakterler: 
            ozel_karakter_var_mi = True

    
    if not kucuk_harf_var_mi:
        print("❌ Hata: Parola en az bir KÜÇÜK harf içermelidir.")
        return False
    elif not buyuk_harf_var_mi:
        print("❌ Hata: Parola en az bir BÜYÜK harf içermelidir.")
        return False
    elif not rakam_var_mi:
        print("❌ Hata: Parola en az bir RAKAM içermelidir.")
        return False
    elif not ozel_karakter_var_mi:
        print("❌ Hata: Parola en az bir ÖZEL KARAKTER (!,@,# vb.) içermelidir.")
        return False
        
    
    return True

def kayit_ol():
    """Yeni kullanıcı kaydı oluşturur."""
    print("\n--- YENİ KAYIT ---")
    kullanici_adi = input("Kullanıcı Adı belirleyin: ").lower().strip() 
    
    
    if kullanici_adi in kullanicilar:
        print("⚠️ Bu kullanıcı adı zaten alınmış. Başka bir tane deneyin.")
        return 
        
    parola = input("Bir Parola belirleyin: ")
    
    
    if parola_gucunu_analiz_et(parola):
        
        kullanicilar[kullanici_adi] = parola
        print(f"✅ Kayıt başarılı! Hoş geldin, {kullanici_adi}.")
    else:
        print("🛑 Kayıt başarısız. Lütfen daha güçlü bir parola belirleyin.")

def giris_yap():
    """Kayıtlı kullanıcıların sisteme girmesini sağlar."""
    print("\n--- GİRİŞ YAP ---")
    kullanici_adi = input("Kullanıcı Adınız: ").lower().strip()
    
    
    if kullanici_adi in kullanicilar:
        parola = input("Parolanız: ")
        
       
        if kullanicilar[kullanici_adi] == parola:
            print(f"🔓 Giriş Başarılı! Sisteme erişim sağlandı.")
        else:
            print("❌ Hatalı parola!")
    else:
        print("❌ Böyle bir kullanıcı bulunamadı. Önce kayıt olmalısınız.")


while True:
    print("\n" + "="*30)
    print(" 🛡️ GÜVENLİK SİSTEMİ 🛡️ ")
    print("="*30)
    print("1 - Kayıt Ol")
    print("2 - Giriş Yap")
    print("3 - Sistemdeki Kayıtlı Kullanıcıları Gör (Geliştirici Modu)")
    print("4 - Çıkış")
    
    secim = input("İşlem seçiniz (1/2/3/4): ")
    
    if secim == '1':
        kayit_ol()
    elif secim == '2':
        giris_yap()
    elif secim == '3':
        print("\n[Veritabanı]:", kullanicilar) # Sözlüğün anlık durumunu görmek için
    elif secim == '4':
        print("Sistem Kapatılıyor...")
        break
    else:
        print("Geçersiz işlem, lütfen tekrar deneyin.")

