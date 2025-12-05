# Test Senaryoları Dokümanı

**Proje Adı:** CRM Backend API  
**Versiyon:** 1.0.0  
**Tarih:** 28 Kasım 2025  
**Teknoloji:** Python 3.12, FastAPI

---

## 1. GENEL BİLGİLER

Bu doküman, CRM Backend API sisteminin test senaryolarını içerir. Her test senaryosu ilgili fonksiyonel gereksinimi test etmek için tasarlanmıştır.

**Test Ortamı:**
- Base URL: `http://localhost:8000`
- API Docs: `http://localhost:8000/api/docs`

---

## 2. BİREYSEL MÜŞTERİ YÖNETİMİ TEST SENARYOLARI

### 2.1 Müşteri Oluşturma Test Senaryoları (FR-001)

#### TS-001: Başarılı Müşteri Oluşturma

**Amaç:** Geçerli verilerle yeni müşteri oluşturulabilmeli.

**Ön Koşullar:**
- API servisi çalışır durumda
- En az 1 account manager sistemde mevcut

**Test Adımları:**
1. POST isteği gönder: `/api/v1/customers/`
2. Request body:
   ```json
   {
     "first_name": "Ahmet",
     "last_name": "Yılmaz",
     "email": "ahmet.yilmaz@example.com",
     "password": "123456",
     "nat_id": "12345678901",
     "father_name": "Mehmet",
     "birth_date": "1990-05-15",
     "account_manager_id": 1
   }
   ```

**Beklenen Sonuç:**
- HTTP Status Code: 201
- Response body:
  ```json
  {
    "success": true,
    "message": "Müşteri başarıyla oluşturuldu",
    "data": {
      "id": 6,
      "first_name": "Ahmet",
      "last_name": "Yılmaz",
      "email": "ahmet.yilmaz@example.com",
      "nat_id": "12345678901",
      "father_name": "Mehmet",
      "birth_date": "1990-05-15",
      "account_manager": {
        "id": 1,
        "first_name": "Ayşe",
        "last_name": "Kara",
        "full_name": "Ayşe Kara"
      }
    }
  }
  ```
- Şifre response'da döndürülmemeli
- Müşteri ID otomatik atanmalı

---

#### TS-002: Duplicate Email ile Müşteri Oluşturma

**Amaç:** Sistemde kayıtlı bir email ile müşteri oluşturulamaz.

**Ön Koşullar:**
- Sistemde `test@example.com` email'i ile kayıtlı müşteri var

**Test Adımları:**
1. POST isteği gönder: `/api/v1/customers/`
2. Request body'de email olarak `test@example.com` kullan

**Beklenen Sonuç:**
- HTTP Status Code: 400
- Response body:
  ```json
  {
    "detail": "Bu email adresi zaten kayıtlı"
  }
  ```

---

#### TS-003: Duplicate TC Kimlik No ile Müşteri Oluşturma

**Amaç:** Sistemde kayıtlı bir TC Kimlik No ile müşteri oluşturulamaz.

**Ön Koşullar:**
- Sistemde `12345678901` TC Kimlik No'su ile kayıtlı müşteri var

**Test Adımları:**
1. POST isteği gönder: `/api/v1/customers/`
2. Request body'de nat_id olarak `12345678901` kullan

**Beklenen Sonuç:**
- HTTP Status Code: 400
- Response body:
  ```json
  {
    "detail": "Bu TC Kimlik No zaten kayıtlı"
  }
  ```

---

#### TS-004: Geçersiz Account Manager ID ile Müşteri Oluşturma

**Amaç:** Mevcut olmayan account manager ID ile müşteri oluşturulamaz.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. POST isteği gönder: `/api/v1/customers/`
2. Request body'de account_manager_id olarak `9999` kullan

**Beklenen Sonuç:**
- HTTP Status Code: 400
- Response body:
  ```json
  {
    "detail": "Müşteri sorumlusu bulunamadı"
  }
  ```

---

#### TS-005: Geçersiz Email Formatı ile Müşteri Oluşturma

**Amaç:** Geçersiz email formatı validasyon hatası vermeli.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. POST isteği gönder: `/api/v1/customers/`
2. Request body'de email olarak `invalidemail` kullan

**Beklenen Sonuç:**
- HTTP Status Code: 422
- Validasyon hatası mesajı döndürülmeli

---

#### TS-006: Eksik Zorunlu Alan ile Müşteri Oluşturma

**Amaç:** Zorunlu alan eksik olduğunda validasyon hatası vermeli.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. POST isteği gönder: `/api/v1/customers/`
2. Request body'de `first_name` alanını gönderme

**Beklenen Sonuç:**
- HTTP Status Code: 422
- Validasyon hatası: "first_name" alanı zorunludur

---

#### TS-007: Minimum Karakter Altında Ad ile Müşteri Oluşturma

**Amaç:** Ad alanı 2 karakterden az olamaz.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. POST isteği gönder: `/api/v1/customers/`
2. Request body'de first_name olarak `A` kullan (1 karakter)

**Beklenen Sonuç:**
- HTTP Status Code: 422
- Validasyon hatası: "first_name" minimum 2 karakter olmalı

---

#### TS-008: TC Kimlik No 11 Haneden Farklı ile Müşteri Oluşturma

**Amaç:** TC Kimlik No tam olarak 11 karakter olmalı.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. POST isteği gönder: `/api/v1/customers/`
2. Request body'de nat_id olarak `123456789` kullan (9 karakter)

**Beklenen Sonuç:**
- HTTP Status Code: 422
- Validasyon hatası: "nat_id" 11 karakter olmalı

---

#### TS-009: Geçersiz Tarih Formatı ile Müşteri Oluşturma

**Amaç:** Doğum tarihi geçerli tarih formatında olmalı.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. POST isteği gönder: `/api/v1/customers/`
2. Request body'de birth_date olarak `15-05-1990` kullan

**Beklenen Sonuç:**
- HTTP Status Code: 422
- Validasyon hatası: Tarih formatı YYYY-MM-DD olmalı

---

### 2.2 Müşteri Listeleme Test Senaryoları (FR-002)

#### TS-010: Tüm Müşterileri Listeleme

**Amaç:** Sistemdeki tüm müşteriler listelenebilmeli.

**Ön Koşullar:**
- Sistemde en az 1 müşteri kayıtlı

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/`

**Beklenen Sonuç:**
- HTTP Status Code: 200
- Response body:
  ```json
  {
    "success": true,
    "message": "Müşteriler başarıyla getirildi",
    "data": {
      "customers": [
        {
          "id": 1,
          "first_name": "...",
          "last_name": "...",
          "email": "...",
          "nat_id": "...",
          "father_name": "...",
          "birth_date": "...",
          "account_manager": {
            "id": 1,
            "first_name": "...",
            "last_name": "...",
            "full_name": "..."
          }
        }
      ],
      "total": 5
    }
  }
  ```
- Her müşteri için account_manager bilgisi dahil olmalı
- Şifre bilgisi döndürülmemeli

---

#### TS-011: Boş Müşteri Listesi

**Amaç:** Hiç müşteri yoksa boş liste dönmeli.

**Ön Koşullar:**
- Sistemde hiç müşteri yok (tüm müşteriler silinmiş)

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/`

**Beklenen Sonuç:**
- HTTP Status Code: 200
- Response body:
  ```json
  {
    "success": true,
    "message": "Müşteriler başarıyla getirildi",
    "data": {
      "customers": [],
      "total": 0
    }
  }
  ```

---

### 2.3 Müşteri Detay Görüntüleme Test Senaryoları (FR-003)

#### TS-012: Başarılı Müşteri Detay Görüntüleme

**Amaç:** Mevcut müşterinin detayları görüntülenebilmeli.

**Ön Koşullar:**
- Sistemde ID'si 1 olan müşteri var

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/1`

**Beklenen Sonuç:**
- HTTP Status Code: 200
- Response body:
  ```json
  {
    "success": true,
    "message": "Müşteri bilgileri başarıyla getirildi",
    "data": {
      "id": 1,
      "first_name": "...",
      "last_name": "...",
      "email": "...",
      "nat_id": "...",
      "father_name": "...",
      "birth_date": "...",
      "account_manager": {
        "id": 1,
        "first_name": "...",
        "last_name": "...",
        "full_name": "..."
      }
    }
  }
  ```
- Account manager bilgisi dahil olmalı
- Şifre bilgisi döndürülmemeli

---

#### TS-013: Var Olmayan Müşteri Detay Görüntüleme

**Amaç:** Mevcut olmayan müşteri ID ile 404 hatası dönmeli.

**Ön Koşullar:**
- Sistemde ID'si 9999 olan müşteri yok

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/9999`

**Beklenen Sonuç:**
- HTTP Status Code: 404
- Response body:
  ```json
  {
    "detail": "Müşteri bulunamadı (ID: 9999)"
  }
  ```

---

### 2.4 Müşteri Güncelleme Test Senaryoları (FR-004)

#### TS-014: Tüm Alanları Güncelleme

**Amaç:** Mevcut müşterinin tüm alanları güncellenebilmeli.

**Ön Koşullar:**
- Sistemde ID'si 1 olan müşteri var

**Test Adımları:**
1. PUT isteği gönder: `/api/v1/customers/1`
2. Request body:
   ```json
   {
     "first_name": "Updated",
     "last_name": "Name",
     "email": "updated@example.com",
     "password": "newpass123",
     "nat_id": "99999999999",
     "father_name": "Updated Father",
     "birth_date": "1985-10-20",
     "account_manager_id": 2
   }
   ```

**Beklenen Sonuç:**
- HTTP Status Code: 200
- Response body:
  ```json
  {
    "success": true,
    "message": "Müşteri başarıyla güncellendi (ID: 1)",
    "data": {
      "id": 1,
      "first_name": "Updated",
      "last_name": "Name",
      "email": "updated@example.com",
      "nat_id": "99999999999",
      "father_name": "Updated Father",
      "birth_date": "1985-10-20",
      "account_manager": {
        "id": 2,
        "first_name": "...",
        "last_name": "...",
        "full_name": "..."
      }
    }
  }
  ```
- Tüm alanlar güncellenmiş olmalı

---

#### TS-015: Partial Update (Sadece Ad Güncelleme)

**Amaç:** Sadece belirtilen alanlar güncellenebilmeli.

**Ön Koşullar:**
- Sistemde ID'si 1 olan müşteri var

**Test Adımları:**
1. PUT isteği gönder: `/api/v1/customers/1`
2. Request body:
   ```json
   {
     "first_name": "NewName"
   }
   ```

**Beklenen Sonuç:**
- HTTP Status Code: 200
- Sadece first_name güncellenmiş olmalı
- Diğer alanlar eski değerlerini korumalı

---

#### TS-016: Email Çakışması ile Güncelleme

**Amaç:** Başka müşteride kayıtlı email ile güncelleme yapılamaz.

**Ön Koşullar:**
- Sistemde ID'si 1 olan müşteri var
- Sistemde ID'si 2 olan müşterinin email'i `existing@example.com`

**Test Adımları:**
1. PUT isteği gönder: `/api/v1/customers/1`
2. Request body'de email olarak `existing@example.com` kullan

**Beklenen Sonuç:**
- HTTP Status Code: 400
- Response body:
  ```json
  {
    "detail": "Bu email adresi zaten kayıtlı"
  }
  ```

---

#### TS-017: TC Kimlik No Çakışması ile Güncelleme

**Amaç:** Başka müşteride kayıtlı TC Kimlik No ile güncelleme yapılamaz.

**Ön Koşullar:**
- Sistemde ID'si 1 olan müşteri var
- Sistemde ID'si 2 olan müşterinin nat_id'si `11111111111`

**Test Adımları:**
1. PUT isteği gönder: `/api/v1/customers/1`
2. Request body'de nat_id olarak `11111111111` kullan

**Beklenen Sonuç:**
- HTTP Status Code: 400
- Response body:
  ```json
  {
    "detail": "Bu TC Kimlik No zaten kayıtlı"
  }
  ```

---

#### TS-018: Geçersiz Account Manager ID ile Güncelleme

**Amaç:** Mevcut olmayan account manager ID ile güncelleme yapılamaz.

**Ön Koşullar:**
- Sistemde ID'si 1 olan müşteri var

**Test Adımları:**
1. PUT isteği gönder: `/api/v1/customers/1`
2. Request body'de account_manager_id olarak `9999` kullan

**Beklenen Sonuç:**
- HTTP Status Code: 400
- Response body:
  ```json
  {
    "detail": "Müşteri sorumlusu bulunamadı"
  }
  ```

---

#### TS-019: Var Olmayan Müşteri Güncelleme

**Amaç:** Mevcut olmayan müşteri ID ile 404 hatası dönmeli.

**Ön Koşullar:**
- Sistemde ID'si 9999 olan müşteri yok

**Test Adımları:**
1. PUT isteği gönder: `/api/v1/customers/9999`
2. Request body ile herhangi bir alan gönder

**Beklenen Sonuç:**
- HTTP Status Code: 404
- Response body:
  ```json
  {
    "detail": "Müşteri bulunamadı"
  }
  ```

---

#### TS-020: Boş Request Body ile Güncelleme

**Amaç:** Hiçbir alan gönderilmezse mevcut değerler korunmalı.

**Ön Koşullar:**
- Sistemde ID'si 1 olan müşteri var

**Test Adımları:**
1. PUT isteği gönder: `/api/v1/customers/1`
2. Request body: `{}`

**Beklenen Sonuç:**
- HTTP Status Code: 200
- Tüm alanlar eski değerlerini korumalı
- Message: "Müşteri başarıyla güncellendi (ID: 1)"

---

### 2.5 Müşteri Silme Test Senaryoları (FR-005)

#### TS-021: Başarılı Müşteri Silme

**Amaç:** Mevcut müşteri silinebilmeli.

**Ön Koşullar:**
- Sistemde ID'si 1 olan müşteri var

**Test Adımları:**
1. DELETE isteği gönder: `/api/v1/customers/1`

**Beklenen Sonuç:**
- HTTP Status Code: 200
- Response body:
  ```json
  {
    "success": true,
    "message": "Müşteri başarıyla silindi (ID: 1)",
    "data": {
      "deleted_customer_id": 1
    }
  }
  ```
- Silinen müşteri artık sistemde bulunmamalı

---

#### TS-022: Var Olmayan Müşteri Silme

**Amaç:** Mevcut olmayan müşteri ID ile 404 hatası dönmeli.

**Ön Koşullar:**
- Sistemde ID'si 9999 olan müşteri yok

**Test Adımları:**
1. DELETE isteği gönder: `/api/v1/customers/9999`

**Beklenen Sonuç:**
- HTTP Status Code: 404
- Response body:
  ```json
  {
    "detail": "Müşteri bulunamadı (ID: 9999)"
  }
  ```

---

#### TS-023: Silinen Müşteriye Tekrar Erişim

**Amaç:** Silinen müşteri tekrar erişilememeli.

**Ön Koşullar:**
- ID'si 1 olan müşteri az önce silindi

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/1`

**Beklenen Sonuç:**
- HTTP Status Code: 404
- Response body:
  ```json
  {
    "detail": "Müşteri bulunamadı (ID: 1)"
  }
  ```

---

## 3. ACCOUNT MANAGER YÖNETİMİ TEST SENARYOLARI

### 3.1 Account Manager Listeleme Test Senaryoları (FR-006)

#### TS-024: Tüm Account Manager'ları Listeleme

**Amaç:** Sistemdeki tüm account manager'lar listelenebilmeli.

**Ön Koşullar:**
- Sistemde en az 1 account manager var

**Test Adımları:**
1. GET isteği gönder: `/api/v1/account-managers/`

**Beklenen Sonuç:**
- HTTP Status Code: 200
- Response body:
  ```json
  {
    "success": true,
    "message": "Müşteri sorumluları başarıyla getirildi",
    "data": {
      "account_managers": [
        {
          "id": 1,
          "first_name": "Ayşe",
          "last_name": "Kara",
          "full_name": "Ayşe Kara"
        },
        {
          "id": 2,
          "first_name": "Mehmet",
          "last_name": "Çelik",
          "full_name": "Mehmet Çelik"
        }
      ],
      "total": 5
    }
  }
  ```
- Her account manager için id, first_name, last_name, full_name döndürülmeli

---

#### TS-025: Account Manager Full Name Oluşturma

**Amaç:** Full name otomatik olarak ad + soyad şeklinde oluşturulmalı.

**Ön Koşullar:**
- Sistemde account manager var

**Test Adımları:**
1. GET isteği gönder: `/api/v1/account-managers/`
2. Response'daki bir account manager'ın full_name alanını kontrol et

**Beklenen Sonuç:**
- full_name = first_name + " " + last_name formatında olmalı
- Örnek: first_name="Ayşe", last_name="Kara" → full_name="Ayşe Kara"

---

## 4. GÜVENLİK TEST SENARYOLARI

### 4.1 Şifre Güvenliği Test Senaryoları (FR-007)

#### TS-026: Şifre Response'da Döndürülmemeli

**Amaç:** Hiçbir API response'unda şifre alanı döndürülmemeli.

**Ön Koşullar:**
- Sistemde müşteri var

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/`
2. Response body'yi kontrol et

**Beklenen Sonuç:**
- Response'da "password" alanı bulunmamalı
- Hiçbir müşteri objesi şifre içermemeli

---

#### TS-027: Müşteri Oluşturma Sonrası Şifre Kontrolü

**Amaç:** Müşteri oluşturma sonrasında şifre döndürülmemeli.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. POST isteği gönder: `/api/v1/customers/`
2. Request body'de password alanı ile gönder
3. Response body'yi kontrol et

**Beklenen Sonuç:**
- Response'da "password" alanı bulunmamalı

---

#### TS-028: Şifre Hashleme Kontrolü

**Amaç:** Şifreler hashlenmiş olarak saklanmalı.

**Ön Koşullar:**
- Müşteri oluşturuldu

**Test Adımları:**
1. Müşteri oluştur (password: "123456")
2. Repository/backend kodunda şifrenin nasıl saklandığını kontrol et

**Beklenen Sonuç:**
- Şifre plain text olarak saklanmamalı
- Hashlenmiş format olmalı (örn: "hashed_123456")

---

### 4.2 CORS Test Senaryoları (FR-008)

#### TS-029: Cross-Origin İstek Testi

**Amaç:** Farklı domainlerden gelen istekler kabul edilmeli.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. Farklı bir origin'den (örn: http://localhost:3000) istek gönder
2. GET isteği gönder: `/api/v1/customers/`

**Beklenen Sonuç:**
- HTTP Status Code: 200
- CORS hatası alınmamalı
- Response başarıyla dönmeli

---

#### TS-030: OPTIONS Preflight İsteği

**Amaç:** Preflight OPTIONS isteği başarılı olmalı.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. OPTIONS isteği gönder: `/api/v1/customers/`
2. Origin header ekle: `Origin: http://localhost:3000`

**Beklenen Sonuç:**
- HTTP Status Code: 200
- Response headers'da CORS headers mevcut olmalı:
  - Access-Control-Allow-Origin
  - Access-Control-Allow-Methods
  - Access-Control-Allow-Headers

---

## 5. API RESPONSE FORMAT TEST SENARYOLARI

### 5.1 Standart Response Yapısı Test Senaryoları (FR-009)

#### TS-031: Başarılı Response Formatı

**Amaç:** Tüm başarılı response'lar standart formatta olmalı.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/`
2. Response body yapısını kontrol et

**Beklenen Sonuç:**
- Response şu alanları içermeli:
  - `success`: boolean (true)
  - `message`: string
  - `data`: object
- Yapı standarda uygun olmalı

---

#### TS-032: Hata Response Formatı

**Amaç:** Tüm hata response'ları standart formatta olmalı.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/9999` (var olmayan ID)
2. Response body yapısını kontrol et

**Beklenen Sonuç:**
- Response şu alanı içermeli:
  - `detail`: string (hata mesajı)
- HTTP status code 4xx veya 5xx olmalı

---

## 6. VERİ SAKLAMA TEST SENARYOLARI

### 6.1 In-Memory Veri Saklama Test Senaryoları (FR-010)

#### TS-033: Uygulama Yeniden Başlatma Testi

**Amaç:** Uygulama yeniden başlatıldığında veriler sıfırlanmalı.

**Ön Koşullar:**
- API servisi çalışır durumda
- Sisteme yeni müşteri eklenmiş

**Test Adımları:**
1. Yeni müşteri oluştur (ID: 6)
2. GET isteği gönder: `/api/v1/customers/6` (müşteri mevcut)
3. Uygulamayı yeniden başlat
4. GET isteği gönder: `/api/v1/customers/6`

**Beklenen Sonuç:**
- Uygulama yeniden başlatılmadan önce müşteri bulunmalı
- Yeniden başlatıldıktan sonra:
  - HTTP Status Code: 404
  - Müşteri bulunamadı mesajı

---

#### TS-034: In-Memory Veri Kalıcılığı

**Amaç:** Aynı oturum içinde veriler korunmalı.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. Yeni müşteri oluştur (ID: 6)
2. 5 dakika bekle
3. GET isteği gönder: `/api/v1/customers/6`

**Beklenen Sonuç:**
- HTTP Status Code: 200
- Müşteri bilgileri döndürülmeli
- Veriler kaybolmamalı

---

### 6.2 Fake Veri Yükleme Test Senaryoları (FR-011)

#### TS-035: Başlangıç Fake Müşteri Verisi

**Amaç:** Uygulama başladığında 5 fake müşteri yüklenmelidir.

**Ön Koşullar:**
- Uygulama yeni başlatıldı

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/`
2. Response'daki total değerini kontrol et

**Beklenen Sonuç:**
- total: 5
- 5 adet müşteri objesi döndürülmeli

---

#### TS-036: Başlangıç Fake Account Manager Verisi

**Amaç:** Uygulama başladığında 5 fake account manager yüklenmelidir.

**Ön Koşullar:**
- Uygulama yeni başlatıldı

**Test Adımları:**
1. GET isteği gönder: `/api/v1/account-managers/`
2. Response'daki total değerini kontrol et
3. Account manager isimlerini kontrol et

**Beklenen Sonuç:**
- total: 5
- Account manager'lar:
  1. Ayşe Kara
  2. Mehmet Çelik
  3. Zeynep Aydın
  4. Burak Öztürk
  5. Elif Şahin

---

## 7. HEALTH CHECK TEST SENARYOLARI

#### TS-037: Root Endpoint Health Check

**Amaç:** Root endpoint API sağlık kontrolü yapmalı.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. GET isteği gönder: `/`

**Beklenen Sonuç:**
- HTTP Status Code: 200
- Response body:
  ```json
  {
    "message": "CRM Backend API is running",
    "version": "1.0.0"
  }
  ```

---

#### TS-038: Health Endpoint Kontrolü

**Amaç:** Health endpoint detaylı sağlık bilgisi vermeli.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. GET isteği gönder: `/health`

**Beklenen Sonuç:**
- HTTP Status Code: 200
- Response body "status": "healthy" içermeli

---

## 8. ENTEGRASYON TEST SENARYOLARI

#### TS-039: Müşteri Oluşturma ve Listeleme Akışı

**Amaç:** Müşteri oluşturulduktan sonra listede görünmeli.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/` (başlangıç sayısını al)
2. POST isteği gönder: `/api/v1/customers/` (yeni müşteri oluştur)
3. GET isteği gönder: `/api/v1/customers/` (güncel listeyi al)

**Beklenen Sonuç:**
- İkinci GET isteğinde total değeri 1 artmış olmalı
- Yeni müşteri listede görünmeli

---

#### TS-040: Müşteri Güncelleme ve Detay Görüntüleme Akışı

**Amaç:** Müşteri güncellendikten sonra detayda güncel bilgiler görünmeli.

**Ön Koşullar:**
- Sistemde ID'si 1 olan müşteri var

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/1` (eski bilgileri al)
2. PUT isteği gönder: `/api/v1/customers/1` (first_name'i güncelle)
3. GET isteği gönder: `/api/v1/customers/1` (güncel bilgileri al)

**Beklenen Sonuç:**
- Üçüncü GET isteğinde first_name güncellenmiş olmalı
- Diğer alanlar değişmemeli

---

#### TS-041: Müşteri Silme ve Listeleme Akışı

**Amaç:** Müşteri silindikten sonra listede görünmemeli.

**Ön Koşullar:**
- Sistemde ID'si 1 olan müşteri var

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/` (başlangıç sayısını al)
2. DELETE isteği gönder: `/api/v1/customers/1`
3. GET isteği gönder: `/api/v1/customers/` (güncel listeyi al)

**Beklenen Sonuç:**
- Üçüncü GET isteğinde total değeri 1 azalmış olmalı
- ID'si 1 olan müşteri listede olmamalı

---

#### TS-042: Account Manager Değiştirme Akışı

**Amaç:** Müşterinin account manager'ı değiştirilebilmeli.

**Ön Koşullar:**
- Sistemde ID'si 1 olan müşteri var (account_manager_id: 1)
- Sistemde ID'si 2 olan account manager var

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/1` (mevcut account manager: 1)
2. PUT isteği gönder: `/api/v1/customers/1` (account_manager_id: 2)
3. GET isteği gönder: `/api/v1/customers/1` (güncel bilgileri al)

**Beklenen Sonuç:**
- Üçüncü GET isteğinde account_manager.id = 2 olmalı
- Account manager bilgileri (first_name, last_name, full_name) güncellenmiş olmalı

---

## 9. PERFORMANS TEST SENARYOLARI

#### TS-043: Çoklu Müşteri Oluşturma

**Amaç:** Ardışık çoklu müşteri oluşturma başarılı olmalı.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. 10 farklı müşteri için POST isteği gönder: `/api/v1/customers/`
2. Her istek farklı email ve nat_id kullanmalı

**Beklenen Sonuç:**
- Tüm istekler HTTP 201 dönmeli
- 10 müşteri başarıyla oluşturulmalı
- GET isteğinde total 15 olmalı (5 fake + 10 yeni)

---

#### TS-044: Büyük Müşteri Listesi Performansı

**Amaç:** Çok sayıda müşteri olsa bile listeleme hızlı olmalı.

**Ön Koşullar:**
- Sistemde 100+ müşteri var

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/`
2. Response süresini ölç

**Beklenen Sonuç:**
- HTTP Status Code: 200
- Response süresi < 2 saniye
- Tüm müşteriler account manager bilgileriyle döndürülmeli

---

## 10. NEGATİF TEST SENARYOLARI

#### TS-045: Geçersiz HTTP Method

**Amaç:** Desteklenmeyen HTTP method'u hata vermeli.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. PATCH isteği gönder: `/api/v1/customers/1`

**Beklenen Sonuç:**
- HTTP Status Code: 405 (Method Not Allowed)

---

#### TS-046: Geçersiz Endpoint

**Amaç:** Var olmayan endpoint 404 dönmeli.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. GET isteği gönder: `/api/v1/nonexistent`

**Beklenen Sonuç:**
- HTTP Status Code: 404

---

#### TS-047: Geçersiz JSON Format

**Amaç:** Bozuk JSON formatı hata vermeli.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. POST isteği gönder: `/api/v1/customers/`
2. Request body: `{invalid json}`

**Beklenen Sonuç:**
- HTTP Status Code: 422
- JSON parse hatası

---

#### TS-048: Null Değerlerle Müşteri Oluşturma

**Amaç:** Zorunlu alanlara null değer gönderilemez.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. POST isteği gönder: `/api/v1/customers/`
2. Request body'de first_name: null gönder

**Beklenen Sonuç:**
- HTTP Status Code: 422
- Validasyon hatası: "first_name" null olamaz

---

#### TS-049: Çok Uzun String ile Müşteri Oluşturma

**Amaç:** Maksimum karakter sınırı aşılmamalı.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. POST isteği gönder: `/api/v1/customers/`
2. Request body'de first_name'e 51 karakterlik string gönder

**Beklenen Sonuç:**
- HTTP Status Code: 422
- Validasyon hatası: "first_name" maksimum 50 karakter olmalı

---

#### TS-050: Negatif ID ile Müşteri Görüntüleme

**Amaç:** Negatif ID ile istek hata vermeli.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. GET isteği gönder: `/api/v1/customers/-1`

**Beklenen Sonuç:**
- HTTP Status Code: 404 veya 422
- Hata mesajı döndürülmeli

---

## 11. SWAGGER/OpenAPI DOKÜMANTASYON TEST SENARYOLARI

#### TS-051: Swagger UI Erişimi

**Amaç:** Swagger UI'a erişilebilmeli.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. Tarayıcıda aç: `http://localhost:8000/api/docs`

**Beklenen Sonuç:**
- Swagger UI sayfası yüklenmeli
- Tüm endpoint'ler listelenmiş olmalı
- "Try it out" özelliği çalışmalı

---

#### TS-052: ReDoc Dokümantasyon Erişimi

**Amaç:** ReDoc dokümantasyonuna erişilebilmeli.

**Ön Koşullar:**
- API servisi çalışır durumda

**Test Adımları:**
1. Tarayıcıda aç: `http://localhost:8000/redoc`

**Beklenen Sonuç:**
- ReDoc sayfası yüklenmeli
- API dokümantasyonu okunabilir formatta olmalı

---

## 12. TEST ÇIKTILARI VE RAPORLAMA

Her test senaryosu için aşağıdaki bilgiler kaydedilmelidir:

- **Test ID:** Test senaryosu numarası (örn: TS-001)
- **Test Adı:** Test senaryosu başlığı
- **Test Tarihi:** Testin çalıştırılma tarihi ve saati
- **Test Durumu:** Başarılı (PASS) / Başarısız (FAIL)
- **Beklenen Sonuç:** Test senaryosunda tanımlanan beklenen sonuç
- **Gerçekleşen Sonuç:** Test sırasında gözlemlenen gerçek sonuç
- **Notlar:** Varsa ek açıklamalar veya bulgular

---

## 13. TEST ÖNCELIKLENDIRME

### Yüksek Öncelikli Testler (P0):
- TS-001: Başarılı Müşteri Oluşturma
- TS-010: Tüm Müşterileri Listeleme
- TS-012: Başarılı Müşteri Detay Görüntüleme
- TS-014: Tüm Alanları Güncelleme
- TS-021: Başarılı Müşteri Silme
- TS-024: Tüm Account Manager'ları Listeleme

### Orta Öncelikli Testler (P1):
- TS-002 to TS-009: Validasyon testleri
- TS-013: Var Olmayan Müşteri Detay Görüntüleme
- TS-015 to TS-019: Güncelleme senaryoları
- TS-022 to TS-023: Silme edge case'leri
- TS-026 to TS-028: Güvenlik testleri

### Düşük Öncelikli Testler (P2):
- TS-029 to TS-030: CORS testleri
- TS-031 to TS-032: Response format testleri
- TS-033 to TS-036: Veri saklama testleri
- TS-037 to TS-038: Health check testleri
- TS-039 to TS-042: Entegrasyon testleri
- TS-043 to TS-044: Performans testleri
- TS-045 to TS-050: Negatif testler
- TS-051 to TS-052: Dokümantasyon testleri

---

**Doküman Sonu**
