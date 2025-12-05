# Fonksiyonel Gereksinimler Dokümanı

**Proje Adı:** CRM Backend API  
**Versiyon:** 1.0.0  
**Tarih:** 28 Kasım 2025  
**Teknoloji:** Python 3.12, FastAPI

---

## 1. GENEL BAKIŞ

Bu doküman, CRM (Customer Relationship Management) Backend API sisteminin fonksiyonel gereksinimlerini tanımlar. Sistem, bireysel müşterilerin yönetimini ve müşteri sorumlularının (account manager) atanmasını sağlar.

---

## 2. BİREYSEL MÜŞTERİ YÖNETİMİ

### 2.1 Müşteri Oluşturma (FR-001)

**Gereksinim:** Sistem, yeni bireysel müşteri kaydı oluşturabilmelidir.

**Zorunlu Alanlar:**
- Ad (first_name): 2-50 karakter arası
- Soyad (last_name): 2-50 karakter arası
- E-posta (email): Geçerli email formatı, sistemde benzersiz olmalı
- Şifre (password): Minimum 6 karakter
- TC Kimlik No (nat_id): 11 haneli, sistemde benzersiz olmalı
- Baba Adı (father_name): 2-50 karakter arası
- Doğum Tarihi (birth_date): Geçerli tarih formatı (YYYY-MM-DD)
- Müşteri Sorumlusu ID (account_manager_id): Geçerli bir account manager ID'si

**İş Kuralları:**
- Email adresi sistemde kayıtlı olmamalıdır
- TC Kimlik No sistemde kayıtlı olmamalıdır
- Account Manager ID sistemde mevcut olmalıdır
- Şifre hashlenmiş olarak saklanmalıdır

**Başarı Durumu:**
- HTTP 201 Created
- Oluşturulan müşteri bilgileri döndürülür (şifre hariç)
- Müşteri sorumlusu bilgileri (ad, soyad, tam ad) dahil edilir
- Başarı mesajı: "Müşteri başarıyla oluşturuldu"

**Hata Durumları:**
- Email kayıtlı ise: HTTP 400 - "Bu email adresi zaten kayıtlı"
- TC Kimlik No kayıtlı ise: HTTP 400 - "Bu TC Kimlik No zaten kayıtlı"
- Account Manager bulunamaz ise: HTTP 400 - "Müşteri sorumlusu bulunamadı"
- Validasyon hatası: HTTP 422 - Detaylı validasyon mesajları

---

### 2.2 Müşteri Listeleme (FR-002)

**Gereksinim:** Sistem, tüm bireysel müşterileri listeleyebilmelidir.

**Fonksiyonellik:**
- Tüm kayıtlı müşteriler listelenir
- Her müşteri için account manager bilgisi dahil edilir
- Toplam müşteri sayısı döndürülür

**Başarı Durumu:**
- HTTP 200 OK
- Müşteri listesi ve toplam sayı döndürülür
- Her müşteri için: ID, ad, soyad, email, TC Kimlik No, baba adı, doğum tarihi, müşteri sorumlusu bilgileri
- Başarı mesajı: "Müşteriler başarıyla getirildi"

**Dönen Bilgiler:**
- Şifre bilgisi güvenlik nedeniyle döndürülmez
- Account manager bilgisi (id, first_name, last_name, full_name) dahildir

---

### 2.3 Müşteri Detay Görüntüleme (FR-003)

**Gereksinim:** Sistem, ID'ye göre belirli bir müşterinin detaylarını görüntüleyebilmelidir.

**Girdi:**
- Müşteri ID (customer_id): Pozitif tamsayı

**Başarı Durumu:**
- HTTP 200 OK
- Müşteri bilgileri döndürülür (şifre hariç)
- Account manager bilgileri dahildir
- Başarı mesajı: "Müşteri bilgileri başarıyla getirildi"

**Hata Durumları:**
- Müşteri bulunamaz ise: HTTP 404 - "Müşteri bulunamadı (ID: {customer_id})"

---

### 2.4 Müşteri Güncelleme (FR-004)

**Gereksinim:** Sistem, mevcut müşteri bilgilerini güncelleyebilmelidir.

**Fonksiyonellik:**
- Partial update desteklenir (sadece gönderilen alanlar güncellenir)
- Tüm alanlar opsiyoneldir

**Güncellenebilir Alanlar:**
- Ad (first_name)
- Soyad (last_name)
- E-posta (email)
- Şifre (password)
- TC Kimlik No (nat_id)
- Baba Adı (father_name)
- Doğum Tarihi (birth_date)
- Müşteri Sorumlusu ID (account_manager_id)

**İş Kuralları:**
- Email güncelleniyorsa, yeni email sistemde başka bir müşteri tarafından kullanılmamalıdır
- TC Kimlik No güncelleniyorsa, yeni TC Kimlik No sistemde başka bir müşteri tarafından kullanılmamalıdır
- Account Manager ID güncelleniyorsa, geçerli bir account manager olmalıdır
- Güncellenmeyen alanlar mevcut değerlerini korur

**Başarı Durumu:**
- HTTP 200 OK
- Güncellenmiş müşteri bilgileri döndürülür
- Başarı mesajı: "Müşteri başarıyla güncellendi (ID: {customer_id})"

**Hata Durumları:**
- Müşteri bulunamaz ise: HTTP 404 - "Müşteri bulunamadı"
- Email başka müşteride kayıtlı ise: HTTP 400 - "Bu email adresi zaten kayıtlı"
- TC Kimlik No başka müşteride kayıtlı ise: HTTP 400 - "Bu TC Kimlik No zaten kayıtlı"
- Account Manager bulunamaz ise: HTTP 400 - "Müşteri sorumlusu bulunamadı"

---

### 2.5 Müşteri Silme (FR-005)

**Gereksinim:** Sistem, ID'ye göre müşteri kaydını silebilmelidir.

**Girdi:**
- Müşteri ID (customer_id): Pozitif tamsayı

**Başarı Durumu:**
- HTTP 200 OK
- Silinen müşteri ID'si döndürülür
- Başarı mesajı: "Müşteri başarıyla silindi (ID: {customer_id})"

**Hata Durumları:**
- Müşteri bulunamaz ise: HTTP 404 - "Müşteri bulunamadı (ID: {customer_id})"

---

## 3. MÜŞTERİ SORUMLUSU (ACCOUNT MANAGER) YÖNETİMİ

### 3.1 Account Manager Listeleme (FR-006)

**Gereksinim:** Sistem, tüm müşteri sorumlularını listeleyebilmelidir.

**Fonksiyonellik:**
- Tüm kayıtlı account manager'lar listelenir
- Toplam account manager sayısı döndürülür

**Başarı Durumu:**
- HTTP 200 OK
- Account manager listesi ve toplam sayı döndürülür
- Her account manager için: ID, ad, soyad, tam ad (ad + soyad)
- Başarı mesajı: "Müşteri sorumluları başarıyla getirildi"

**Dönen Bilgiler:**
- id: Account manager ID'si
- first_name: Ad
- last_name: Soyad
- full_name: Tam ad (otomatik oluşturulur)

---

## 4. VERİ DOĞRULAMA KURALLARI

### 4.1 Alan Validasyonları

**Ad ve Soyad:**
- Minimum 2 karakter
- Maksimum 50 karakter

**E-posta:**
- Geçerli email formatında olmalı (örn: user@example.com)
- Sistemde benzersiz olmalı

**Şifre:**
- Minimum 6 karakter
- Maksimum 100 karakter

**TC Kimlik No:**
- Tam olarak 11 karakter olmalı
- Sistemde benzersiz olmalı

**Baba Adı:**
- Minimum 2 karakter
- Maksimum 50 karakter

**Doğum Tarihi:**
- Geçerli tarih formatı: YYYY-MM-DD (örn: 1990-05-15)

**Account Manager ID:**
- Pozitif tamsayı
- Sistemde mevcut bir account manager ID'si olmalı

---

## 5. GÜVENLİK GEREKSİNİMLERİ

### 5.1 Şifre Güvenliği (FR-007)

**Gereksinim:** Müşteri şifreleri güvenli bir şekilde saklanmalıdır.

**İş Kuralları:**
- Şifreler hashlenmiş formatta saklanır
- Hiçbir API response'unda şifre döndürülmez
- Şifre güncellemelerinde yeni şifre hashlenmelidir

### 5.2 CORS Yapılandırması (FR-008)

**Gereksinim:** Sistem, tüm domainlerden gelen isteklere izin vermelidir.

**Yapılandırma:**
- Tüm originlere izin verilir
- Tüm HTTP metodlarına izin verilir (GET, POST, PUT, DELETE, OPTIONS)
- Credentials desteklenir
- Tüm header'lara izin verilir

---

## 6. API RESPONSE FORMATI

### 6.1 Standart Response Yapısı (FR-009)

**Gereksinim:** Tüm API yanıtları standart bir formatta olmalıdır.

**Başarılı Response Formatı:**
```json
{
  "success": true,
  "message": "İşlem açıklayıcı mesajı",
  "data": {
    // İlgili veri objesi
  }
}
```

**Hata Response Formatı:**
```json
{
  "detail": "Hata mesajı"
}
```

---

## 7. VERİ SAKLAMA

### 7.1 In-Memory Veri Saklama (FR-010)

**Gereksinim:** Sistem, verileri in-memory (bellekte) saklamalıdır.

**Fonksiyonellik:**
- Veritabanı kullanılmaz
- Tüm veriler uygulama çalışma zamanında bellekte tutulur
- Uygulama yeniden başlatıldığında veriler sıfırlanır
- Sistem başlatıldığında fake (örnek) veriler otomatik yüklenir

### 7.2 Fake Veri Yükleme (FR-011)

**Gereksinim:** Sistem başlatıldığında örnek veriler yüklenmelidir.

**Yüklenen Veriler:**
- 5 adet örnek müşteri
- 5 adet örnek account manager

**Account Manager Örnekleri:**
1. Ayşe Kara
2. Mehmet Çelik
3. Zeynep Aydın
4. Burak Öztürk
5. Elif Şahin

---

## 8. API ENDPOİNT LİSTESİ

### 8.1 Müşteri Endpoints

| Method | Endpoint | Açıklama | Gereksinim |
|--------|----------|----------|------------|
| POST | /api/v1/customers/ | Yeni müşteri oluştur | FR-001 |
| GET | /api/v1/customers/ | Tüm müşterileri listele | FR-002 |
| GET | /api/v1/customers/{id} | Müşteri detayı | FR-003 |
| PUT | /api/v1/customers/{id} | Müşteri güncelle | FR-004 |
| DELETE | /api/v1/customers/{id} | Müşteri sil | FR-005 |

### 8.2 Account Manager Endpoints

| Method | Endpoint | Açıklama | Gereksinim |
|--------|----------|----------|------------|
| GET | /api/v1/account-managers/ | Tüm account manager'ları listele | FR-006 |

### 8.3 Health Check Endpoints

| Method | Endpoint | Açıklama |
|--------|----------|----------|
| GET | / | API sağlık kontrolü |
| GET | /health | Detaylı sağlık kontrolü |

---

## 9. KAPSAM DIŞI

Aşağıdaki özellikler bu versiyonda kapsam dışıdır:

- Kurumsal müşteri yönetimi
- Kullanıcı kimlik doğrulama (authentication)
- Kullanıcı yetkilendirme (authorization)
- Kalıcı veritabanı kullanımı
- Müşteri arama ve filtreleme
- Sayfalama (pagination)
- Raporlama özellikleri
- Email gönderimi
- Dosya yükleme
- Log yönetimi
- Audit trail (işlem geçmişi)

---

## 10. SÖZLÜK

**Account Manager (Müşteri Sorumlusu):** Müşterilerden sorumlu olan personel.

**Bireysel Müşteri:** Sisteme kayıtlı gerçek kişi müşteriler.

**In-Memory:** Verilerin kalıcı bir veritabanı yerine uygulama belleğinde tutulması.

**Partial Update:** Bir kaydın sadece belirtilen alanlarının güncellenmesi, diğer alanların mevcut değerlerini koruması.

**Hash:** Şifrelerin geri döndürülemez şekilde şifrelenmesi.

---

**Doküman Sonu**
