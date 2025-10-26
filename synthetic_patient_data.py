import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta
import uuid

# Faker instance for Turkish locale
fake = Faker('tr_TR')

def generate_synthetic_patient_data(num_patients=100, num_samples_per_patient=3):
    """
    Sentetik hasta sonuçları üretir
    
    Args:
        num_patients (int): Üretilecek hasta sayısı
        num_samples_per_patient (int): Her hasta için üretilecek sample sayısı
    
    Returns:
        pd.DataFrame: Sentetik hasta verileri
    """
    
    # Test isimleri ve referans aralıkları - v1.1.0 güncellemesi
    test_configs = {
        "ALT": {"unit": "U/L", "ref_min": 7, "ref_max": 56, "abnormal_prob": 0.20},
        "Glukoz": {"unit": "mg/dL", "ref_min": 70, "ref_max": 100, "abnormal_prob": 0.15},
        "Hemoglobin": {"unit": "g/dL", "ref_min": 12.0, "ref_max": 16.0, "abnormal_prob": 0.12},
        "Kalsiyum": {"unit": "mg/dL", "ref_min": 8.5, "ref_max": 10.5, "abnormal_prob": 0.10},
        "Kreatinin": {"unit": "mg/dL", "ref_min": 0.6, "ref_max": 1.2, "abnormal_prob": 0.12},
        "LDH": {"unit": "U/L", "ref_min": 140, "ref_max": 280, "abnormal_prob": 0.15},
        "Potasyum": {"unit": "mEq/L", "ref_min": 3.5, "ref_max": 5.0, "abnormal_prob": 0.10},
        "Sodyum": {"unit": "mEq/L", "ref_min": 136, "ref_max": 145, "abnormal_prob": 0.08},
        "Total Bilirubin": {"unit": "mg/dL", "ref_min": 0.3, "ref_max": 1.2, "abnormal_prob": 0.15},
        "Total Protein": {"unit": "g/dL", "ref_min": 6.0, "ref_max": 8.3, "abnormal_prob": 0.08},
        "Trigliserid": {"unit": "mg/dL", "ref_min": 50, "ref_max": 150, "abnormal_prob": 0.18}
    }
    
    data = []
    
    for patient_idx in range(num_patients):
        # Hasta bilgileri
        patient_id = f"P{patient_idx + 1:04d}"
        age = random.randint(18, 85)
        gender = random.choice(['M', 'F'])
        
        # Her hasta için birden fazla sample
        for sample_idx in range(num_samples_per_patient):
            sample_id = f"{patient_id}_S{sample_idx + 1}"
            
            # Sample admission time (son 30 gün içinde rastgele)
            days_ago = random.randint(0, 30)
            hours_ago = random.randint(0, 23)
            admission_time = datetime.now() - timedelta(days=days_ago, hours=hours_ago)
            
            # Sample ID'ye bağlı interference değerleri (aynı sample için aynı değerler)
            np.random.seed(hash(sample_id) % 2**32)  # Sample ID'ye göre seed
            
            # Hemolysis değeri (0-4 arası, çoğunlukla 0-1)
            hemolysis_value = np.random.choice([0, 1, 2, 3, 4], p=[0.7, 0.2, 0.07, 0.02, 0.01])
            
            # Icterus değeri (0-4 arası, çoğunlukla 0-1)
            icterus_value = np.random.choice([0, 1, 2, 3, 4], p=[0.8, 0.15, 0.04, 0.008, 0.002])
            
            # Lipemia değeri (0-4 arası, çoğunlukla 0-1)
            lipemia_value = np.random.choice([0, 1, 2, 3, 4], p=[0.75, 0.2, 0.04, 0.008, 0.002])
            
            # Her test için veri üret
            for test_name, config in test_configs.items():
                # Test değeri üretimi
                if random.random() < config["abnormal_prob"]:
                    # Anormal değer üret
                    if random.random() < 0.5:
                        # Düşük değer
                        test_value = random.uniform(config["ref_min"] * 0.3, config["ref_min"] * 0.9)
                        test_flag = "L"  # Low
                    else:
                        # Yüksek değer
                        test_value = random.uniform(config["ref_max"] * 1.1, config["ref_max"] * 2.0)
                        test_flag = "H"  # High
                else:
                    # Normal değer
                    test_value = random.uniform(config["ref_min"], config["ref_max"])
                    test_flag = "N"  # Normal
                
                # Interference etkisi (hemolysis, icterus, lipemia değerlerine göre)
                if hemolysis_value > 2:
                    # Hemolysis yüksekse bazı testlerde değer düşebilir
                    if test_name in ["Potasyum", "ALT", "LDH"]:
                        test_value *= random.uniform(0.7, 0.95)
                
                if icterus_value > 2:
                    # Icterus yüksekse bilirubin testlerinde artış
                    if "Bilirubin" in test_name:
                        test_value *= random.uniform(1.1, 1.5)
                
                if lipemia_value > 2:
                    # Lipemia yüksekse bazı testlerde etki
                    if test_name in ["Kalsiyum", "Total Protein", "Trigliserid"]:
                        test_value *= random.uniform(0.8, 1.1)
                
                # Değeri uygun ondalık basamak sayısına yuvarla
                if test_name in ["Glukoz", "Kreatinin", "Sodyum", "Potasyum", "ALT", "LDH", "Trigliserid"]:
                    test_value = round(test_value, 1)
                else:
                    test_value = round(test_value, 2)
                
                # Satır ekle
                row = {
                    'patient_id': patient_id,
                    'sample_id': sample_id,
                    'age': age,
                    'gender': gender,
                    'sample_lab_admission_time': admission_time.strftime('%Y-%m-%d %H:%M:%S'),
                    'hemolysis_value': hemolysis_value,
                    'icterus_value': icterus_value,
                    'lipemia_value': lipemia_value,
                    'test_name': test_name,
                    'test_value': test_value,
                    'test_flag': test_flag,
                    'reference_min': config["ref_min"],
                    'reference_max': config["ref_max"]
                }
                
                data.append(row)
    
    return pd.DataFrame(data)

def save_to_csv(df, filename="synthetic_patient_data.csv"):
    """
    DataFrame'i CSV dosyasına kaydeder
    """
    df.to_csv(filename, index=False, encoding='utf-8-sig')
    print(f"Veri {filename} dosyasına kaydedildi.")
    print(f"Toplam {len(df)} satır veri üretildi.")
    print(f"Toplam {df['patient_id'].nunique()} hasta, {df['sample_id'].nunique()} sample.")

def main():
    """
    Ana fonksiyon - sentetik veri üretir ve kaydeder
    """
    print("Sentetik hasta verisi üretiliyor...")
    
    # 50 hasta, her hasta için 2 sample üret
    df = generate_synthetic_patient_data(num_patients=50, num_samples_per_patient=2)
    
    # CSV'ye kaydet
    save_to_csv(df)
    
    # İstatistikler
    print("\n=== VERİ İSTATİSTİKLERİ ===")
    print(f"Toplam hasta sayısı: {df['patient_id'].nunique()}")
    print(f"Toplam sample sayısı: {df['sample_id'].nunique()}")
    print(f"Toplam test sayısı: {len(df)}")
    print(f"Test türleri: {df['test_name'].nunique()}")
    
    print("\n=== TEST DAĞILIMI ===")
    print(df['test_name'].value_counts())
    
    print("\n=== ANORMAL DEĞER DAĞILIMI ===")
    print(df['test_flag'].value_counts())
    
    print("\n=== INTERFERENCE DAĞILIMI ===")
    print("Hemolysis dağılımı:")
    print(df['hemolysis_value'].value_counts().sort_index())
    print("\nIcterus dağılımı:")
    print(df['icterus_value'].value_counts().sort_index())
    print("\nLipemia dağılımı:")
    print(df['lipemia_value'].value_counts().sort_index())
    
    # İlk 10 satırı göster
    print("\n=== İLK 10 SATIR ===")
    print(df.head(10).to_string())

if __name__ == "__main__":
    main()

