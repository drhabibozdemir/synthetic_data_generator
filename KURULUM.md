# 🛠️ Kurulum Rehberi - Sentetik Hasta Verisi Üretici v1.1.0

Bu rehber, Sentetik Hasta Verisi Üretici v1.1.0'ı kurmanız ve çalıştırmanız için gerekli adımları içerir.

## 📋 Sistem Gereksinimleri

### Minimum Gereksinimler
- **Python**: 3.8 veya üzeri
- **RAM**: 4GB (önerilen 8GB)
- **Disk Alanı**: 500MB
- **İşletim Sistemi**: Windows 10/11, macOS 10.14+, Ubuntu 18.04+

### Önerilen Gereksinimler
- **Python**: 3.9 veya üzeri
- **RAM**: 8GB veya üzeri
- **Disk Alanı**: 1GB
- **Tarayıcı**: Chrome, Firefox, Safari (en son sürümler)

## 🚀 Kurulum Adımları

### 1. Python Kurulumu

#### Windows
1. [Python.org](https://www.python.org/downloads/) adresinden Python 3.9+ indirin
2. Kurulum sırasında "Add Python to PATH" seçeneğini işaretleyin
3. Kurulumu tamamlayın

#### macOS
```bash
# Homebrew ile
brew install python

# Veya resmi installer ile
# https://www.python.org/downloads/macos/
```

#### Ubuntu/Debian
```bash
sudo apt update
sudo apt install python3 python3-pip
```

### 2. Proje Kurulumu

#### Proje Dosyalarını İndirin
```bash
# Proje klasörüne gidin
cd synthetic_data_generator/synthData_v1.1.0

# Gereksinimleri yükleyin
pip install -r requirements.txt
```

#### Manuel Kurulum
```bash
# Gerekli paketleri tek tek yükleyin
pip install streamlit
pip install pandas
pip install numpy
pip install faker
pip install openpyxl
```

### 3. Uygulamayı Çalıştırma

#### Streamlit Uygulaması
```bash
# Ana uygulamayı çalıştırın
streamlit run streamlit_app_simple.py
```

#### Terminal Çıktısı
Uygulama başlatıldığında şu çıktıyı göreceksiniz:
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.1.100:8501
```

#### Tarayıcıda Açma
- Otomatik olarak tarayıcı açılacaktır
- Açılmazsa `http://localhost:8501` adresine gidin

## 🔧 Konfigürasyon

### Port Değiştirme
```bash
# Farklı port kullanmak için
streamlit run streamlit_app_simple.py --server.port 8502
```

### Host Ayarlama
```bash
# Tüm IP'lerden erişim için
streamlit run streamlit_app_simple.py --server.address 0.0.0.0
```

### Konfigürasyon Dosyası
`~/.streamlit/config.toml` dosyası oluşturarak kalıcı ayarlar yapabilirsiniz:

```toml
[server]
port = 8501
address = "localhost"
headless = false

[browser]
gatherUsageStats = false
```

## 🐛 Sorun Giderme

### Yaygın Sorunlar

#### 1. Port Zaten Kullanımda
```bash
# Farklı port kullanın
streamlit run streamlit_app_simple.py --server.port 8502
```

#### 2. Paket Bulunamadı Hatası
```bash
# Paketleri yeniden yükleyin
pip install --upgrade -r requirements.txt
```

#### 3. Python Sürüm Uyumsuzluğu
```bash
# Python sürümünü kontrol edin
python --version

# Gerekirse Python'u güncelleyin
```

#### 4. Tarayıcı Açılmıyor
- Manuel olarak `http://localhost:8501` adresine gidin
- Firewall ayarlarını kontrol edin
- Antivirus yazılımını geçici olarak devre dışı bırakın

### Log Dosyaları
Hata durumunda log dosyalarını kontrol edin:
```bash
# Streamlit log'ları
streamlit run streamlit_app_simple.py --logger.level debug
```

## 📊 Test Etme

### Temel Fonksiyon Testi
1. Uygulamayı başlatın
2. Sol panelden parametreleri ayarlayın
3. "Sentetik Veri Üret" butonuna tıklayın
4. Veri üretiminin başarılı olduğunu kontrol edin

### Veri Doğrulama
```python
# Python ile test
from synthetic_patient_data import generate_synthetic_patient_data

# Test verisi üret
df = generate_synthetic_patient_data(num_patients=10, num_samples_per_patient=2)
print(f"Üretilen veri: {len(df)} satır")
print(f"Test türleri: {df['test_name'].unique()}")
```

## 🔄 Güncelleme

### Yeni Sürüm Kurulumu
```bash
# Yeni sürümü indirin
# Eski dosyaları yedekleyin
cp -r synthData_v1.1.0 synthData_v1.1.0_backup

# Yeni dosyaları kopyalayın
# Gereksinimleri güncelleyin
pip install --upgrade -r requirements.txt
```

## 📁 Dosya Yapısı Kontrolü

Kurulum sonrası dosya yapısı şöyle olmalıdır:
```
synthData_v1.1.0/
├── streamlit_app_simple.py
├── synthetic_patient_data.py
├── requirements.txt
├── README.md
├── KURULUM.md
└── __pycache__/ (otomatik oluşur)
```

## 🆘 Yardım ve Destek

### Dokümantasyon
- `README.md`: Genel bilgiler
- `KURULUM.md`: Bu dosya
- Streamlit dokümantasyonu: https://docs.streamlit.io/

### Hata Bildirimi
Sorun yaşarsanız:
1. Hata mesajını kaydedin
2. Python ve paket sürümlerini kontrol edin
3. Sistem bilgilerinizi not edin
4. Issue açın veya iletişime geçin

### Topluluk Desteği
- GitHub Issues
- Stack Overflow
- Streamlit Community Forum

## ✅ Kurulum Doğrulama

Kurulumun başarılı olduğunu doğrulamak için:

1. **Python Kontrolü**:
   ```bash
   python --version
   ```

2. **Paket Kontrolü**:
   ```bash
   pip list | grep streamlit
   ```

3. **Uygulama Kontrolü**:
   ```bash
   streamlit run streamlit_app_simple.py
   ```

4. **Tarayıcı Kontrolü**: `http://localhost:8501` adresine erişim

Tüm adımlar başarılıysa kurulum tamamlanmıştır! 🎉

