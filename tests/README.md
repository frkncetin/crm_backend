# Test Komutları

## Tüm Unit Testleri Çalıştırma

```bash
pytest tests/unit/ -v
```

## Belirli Bir Test Dosyasını Çalıştırma

```bash
# Customer Repository testleri
pytest tests/unit/test_customer_repository.py -v

# Customer Service testleri
pytest tests/unit/test_customer_service.py -v

# Customer Endpoints testleri
pytest tests/unit/test_customer_endpoints.py -v

# Account Manager Repository testleri
pytest tests/unit/test_account_manager_repository.py -v

# Account Manager Service testleri
pytest tests/unit/test_account_manager_service.py -v

# Account Manager Endpoints testleri
pytest tests/unit/test_account_manager_endpoints.py -v

# Models ve Schemas testleri
pytest tests/unit/test_models_schemas.py -v
```

## Belirli Bir Test Sınıfını Çalıştırma

```bash
pytest tests/unit/test_customer_repository.py::TestCustomerRepository -v
pytest tests/unit/test_customer_service.py::TestCustomerServiceCreate -v
```

## Belirli Bir Test Fonksiyonunu Çalıştırma

```bash
pytest tests/unit/test_customer_repository.py::TestCustomerRepository::test_create_customer -v
```

## Coverage Raporu ile Test Çalıştırma

```bash
# HTML coverage raporu oluştur
pytest tests/unit/ --cov=app --cov-report=html

# Terminal'de coverage raporu göster
pytest tests/unit/ --cov=app --cov-report=term-missing
```

## Test Sonuçlarını Detaylı Gösterme

```bash
# Verbose mode
pytest tests/unit/ -v

# Daha detaylı output
pytest tests/unit/ -vv

# Test output'larını göster (print statements)
pytest tests/unit/ -v -s
```

## Başarısız Testleri Yeniden Çalıştırma

```bash
# İlk başarısız testte dur
pytest tests/unit/ -x

# Son çalıştırmada başarısız olan testleri tekrar çalıştır
pytest tests/unit/ --lf

# Başarısız testleri önce çalıştır, sonra diğerlerini
pytest tests/unit/ --ff
```

## Test İstatistikleri

```bash
# Özet istatistikler
pytest tests/unit/ --tb=short

# En yavaş 10 testi göster
pytest tests/unit/ --durations=10
```

## Marker'lara Göre Test Çalıştırma

```bash
# Sadece belirli marker'lı testler (eğer tanımlanmışsa)
pytest tests/unit/ -m "slow"
pytest tests/unit/ -m "not slow"
```

## Paralel Test Çalıştırma (pytest-xdist gerektirir)

```bash
# 4 işlemci ile paralel çalıştır
pytest tests/unit/ -n 4
```

## Windows'da Test Çalıştırma

```cmd
cd c:\SeleniumGithub\crm_backend
python -m pytest tests/unit/ -v
```

## Test Kapsama Alanları

### Repository Tests
- `test_customer_repository.py`: 22 test - Customer repository CRUD operasyonları
- `test_account_manager_repository.py`: 10 test - Account Manager repository operasyonları

### Service Tests
- `test_customer_service.py`: 20+ test - Customer business logic testleri
- `test_account_manager_service.py`: 9 test - Account Manager business logic testleri

### API Endpoint Tests
- `test_customer_endpoints.py`: 18+ test - Customer REST API endpoint testleri
- `test_account_manager_endpoints.py`: 5 test - Account Manager REST API testleri

### Model & Schema Tests
- `test_models_schemas.py`: 20+ test - Pydantic model ve schema validasyon testleri

## Test Senaryoları Eşleştirmesi

Bu unit testler `TestScenarios.md` dosyasındaki test senaryolarını kapsar:

- **TS-001 to TS-009**: Customer oluşturma testleri
- **TS-010 to TS-011**: Customer listeleme testleri
- **TS-012 to TS-013**: Customer detay görüntüleme testleri
- **TS-014 to TS-020**: Customer güncelleme testleri
- **TS-021 to TS-023**: Customer silme testleri
- **TS-024 to TS-025**: Account Manager testleri
- **TS-026**: Şifre güvenliği testleri
- **TS-031 to TS-032**: Response format testleri

## Test Yapısı

```
tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_customer_repository.py      # Repository layer testleri
│   ├── test_customer_service.py         # Service layer testleri
│   ├── test_customer_endpoints.py       # API endpoint testleri
│   ├── test_account_manager_repository.py
│   ├── test_account_manager_service.py
│   ├── test_account_manager_endpoints.py
│   └── test_models_schemas.py           # Model & Schema validasyon testleri
└── integration/
    └── __init__.py
```

## Beklenen Sonuç

Tüm testler başarıyla geçmelidir:
- Repository testleri: CRUD operasyonlarını test eder
- Service testleri: Business logic ve validasyonları test eder
- Endpoint testleri: API endpoint'lerini ve response formatlarını test eder
- Model testleri: Pydantic validasyonlarını test eder
