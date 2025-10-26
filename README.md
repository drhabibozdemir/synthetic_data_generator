# 🏥 Sentetik Hasta Verisi Üretici v1.1.0

Bu proje, laboratuvar test sonuçları için gerçekçi sentetik hasta verisi üreten bir Streamlit uygulamasıdır.

## 🚀 Özellikler

- **Interaktif Web Arayüzü**: Streamlit ile kullanıcı dostu arayüz
- **Özelleştirilebilir Parametreler**: Hasta sayısı, sample sayısı, anormal değer olasılığı
- **Gerçekçi Veri**: 11 farklı laboratuvar testi ile gerçekçi referans aralıkları
- **Interference Simülasyonu**: Hemolysis, icterus, lipemia etkileri
- **Görselleştirme**: Plotly ile interaktif grafikler
- **Veri İndirme**: CSV ve Excel formatında veri indirme
- **Çoklu Sayfa Excel**: İstatistikler, analizler ve özetlerle birlikte

## 📊 Test Türleri (v1.1.0 Güncellemesi)

### Yeni Test Konfigürasyonu
- **ALT**: Alanin aminotransferaz (7-56 U/L)
- **Glukoz**: Kan şekeri (70-100 mg/dL)
- **Hemoglobin**: Hemoglobin seviyesi (12.0-16.0 g/dL)
- **Kalsiyum**: Serum kalsiyum (8.5-10.5 mg/dL)
- **Kreatinin**: Serum kreatinin (0.6-1.2 mg/dL)
- **LDH**: Laktat dehidrogenaz (140-280 U/L)
- **Potasyum**: Serum potasyum (3.5-5.0 mEq/L)
- **Sodyum**: Serum sodyum (136-145 mEq/L)
- **Total Bilirubin**: Total bilirubin (0.3-1.2 mg/dL)
- **Total Protein**: Total protein (6.0-8.3 g/dL)
- **Trigliserid**: Trigliserid seviyesi (50-150 mg/dL)

## 🆕 v1.1.0 Değişiklikleri

### Test Güncellemeleri
- ✅ **Eklenen Testler**: Hemoglobin, LDH, Trigliserid
- ❌ **Kaldırılan Testler**: Klor, Direkt Bilirubin, Albümin
- 🔄 **Güncellenen Testler**: Total Bilirubin (isim standardizasyonu)

### Interference Etkileri Güncellemesi
- **Hemolysis**: Potasyum, ALT ve LDH değerlerini etkiler
- **Icterus**: Total Bilirubin testlerini etkiler
- **Lipemia**: Kalsiyum, Total Protein ve Trigliserid testlerini etkiler

## 🛠️ Kurulum

1. **Gereksinimleri yükleyin:**
```bash
pip install -r requirements.txt
```

2. **Uygulamayı çalıştırın:**
```bash
streamlit run streamlit_app_simple.py
```

3. **Tarayıcıda açın:**
```
http://localhost:8501
```

## 📋 Kullanım

### 1. Parametre Ayarlama
- Sol panelden hasta sayısını, sample sayısını ayarlayın
- Anormal değer olasılığını belirleyin
- Interference seviyelerini ayarlayın

### 2. Veri Üretimi
- "Sentetik Veri Üret" butonuna tıklayın
- Progress bar ile ilerlemeyi takip edin

### 3. Veri Analizi
- **Veri Tablosu**: Üretilen veriyi tablo halinde görün
- **Hasta Detayları**: Hasta bazında detaylı analiz
- **İstatistikler**: Temel istatistikleri inceleyin
- **İndirme**: CSV ve Excel dosyalarını indirin

## 🔬 Teknik Detaylar

### Veri Yapısı
- **Patient ID**: Benzersiz hasta kimliği
- **Sample ID**: Benzersiz sample kimliği
- **Demografik**: Yaş, cinsiyet
- **Zaman**: Lab admission time
- **Interference**: Hemolysis, icterus, lipemia değerleri
- **Test Sonuçları**: Test adı, değer, flag, referans aralığı

### Interference Etkileri (v1.1.0)
- **Hemolysis**: Potasyum, ALT ve LDH değerlerini düşürür
- **Icterus**: Total Bilirubin değerlerini artırır
- **Lipemia**: Kalsiyum, Total Protein ve Trigliserid değerlerini etkiler

## 📁 Dosya Yapısı

```
├── streamlit_app_simple.py     # Ana Streamlit uygulaması (v1.1.0)
├── synthetic_patient_data.py   # Veri üretimi modülü (v1.1.0)
├── requirements.txt            # Python gereksinimleri
├── README.md                   # Bu dosya
└── synthetic_patient_data_*.csv # Üretilen örnek veri
```

## 🎯 Kullanım Senaryoları

- **Eğitim**: Tıp öğrencileri için örnek veri
- **Test**: Laboratuvar sistemleri için test verisi
- **Araştırma**: Veri analizi algoritmaları için sentetik veri
- **Geliştirme**: Yazılım geliştirme için örnek veri

## 🔧 Gelişmiş Özellikler

### Filtreleme
- Test türüne göre filtreleme
- Normal/anormal değer filtreleme
- Satır sayısı sınırlama

### Görselleştirme
- Bar chart ile test değerleri dağılımı
- Histogram ile interference seviyeleri
- Bar chart ile yaş grupları analizi

### İstatistikler
- Temel sayısal istatistikler
- Test dağılımı
- Anormal değer oranı

## 📈 Gelecek Geliştirmeler

- [ ] Daha fazla test türü ekleme
- [ ] Hastalık senaryoları simülasyonu
- [ ] Zaman serisi analizi
- [ ] Makine öğrenmesi entegrasyonu
- [ ] Veritabanı desteği

## 🔄 Versiyon Geçmişi

### v1.1.0 (Mevcut)
- ✅ 11 yeni test türü eklendi
- ✅ Interference etkileri güncellendi
- ✅ Test konfigürasyonları optimize edildi
- ✅ UI güncellemeleri

### v1.0.0
- ✅ İlk sürüm
- ✅ 11 temel test türü
- ✅ Interference simülasyonu
- ✅ Streamlit arayüzü

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/AmazingFeature`)
3. Commit yapın (`git commit -m 'Add some AmazingFeature'`)
4. Push yapın (`git push origin feature/AmazingFeature`)
5. Pull Request oluşturun

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## 📞 İletişim

Sorularınız için issue açabilir veya pull request gönderebilirsiniz.

