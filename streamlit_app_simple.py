import streamlit as st
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta
from synthetic_patient_data import generate_synthetic_patient_data
import io

def generate_synthetic_patient_data_with_config(num_patients, num_samples_per_patient, test_configs, 
                                               hemolysis_prob, icterus_prob, lipemia_prob,
                                               test_distribution="Eşit Dağıtım", tests_per_sample=11):
    """
    Konfigürasyon ile sentetik hasta verisi üretir
    """
    fake = Faker('tr_TR')
    data = []
    
    for patient_idx in range(num_patients):
        patient_id = f"P{patient_idx + 1:04d}"
        age = random.randint(18, 85)
        gender = random.choice(['M', 'F'])
        
        for sample_idx in range(num_samples_per_patient):
            sample_id = f"{patient_id}_S{sample_idx + 1}"
            
            days_ago = random.randint(0, 30)
            hours_ago = random.randint(0, 23)
            admission_time = datetime.now() - timedelta(days=days_ago, hours=hours_ago)
            
            # Sample ID'ye bağlı interference değerleri
            np.random.seed(hash(sample_id) % 2**32)
            
            # Interference değerleri
            hemolysis_value = 0
            if random.random() < hemolysis_prob:
                hemolysis_value = 1
            
            icterus_value = 0
            if random.random() < icterus_prob:
                icterus_value = 1
            
            lipemia_value = 0
            if random.random() < lipemia_prob:
                lipemia_value = 1
            
            # Test seçimi - dağıtım yöntemine göre
            if test_distribution == "Eşit Dağıtım":
                # Eşit dağıtım: Her sample'da belirli sayıda test
                available_tests = list(test_configs.keys())
                if tests_per_sample >= len(available_tests):
                    selected_tests = available_tests
                else:
                    # Sample ID'ye göre deterministik seçim
                    np.random.seed(hash(sample_id) % 2**32)
                    selected_tests = np.random.choice(available_tests, size=tests_per_sample, replace=False)
            else:
                # Random dağıtım: Tüm testler
                selected_tests = list(test_configs.keys())
            
            # Seçilen testler için veri üret
            for test_name in selected_tests:
                config = test_configs[test_name]
                if random.random() < config["abnormal_prob"]:
                    if random.random() < 0.5:
                        test_value = random.uniform(config["ref_min"] * 0.3, config["ref_min"] * 0.9)
                        test_flag = "L"
                    else:
                        test_value = random.uniform(config["ref_max"] * 1.1, config["ref_max"] * 2.0)
                        test_flag = "H"
                else:
                    test_value = random.uniform(config["ref_min"], config["ref_max"])
                    test_flag = "N"
                
                # Interference etkisi
                if hemolysis_value == 1:
                    if test_name in ["Potasyum", "ALT", "LDH"]:
                        test_value *= random.uniform(0.7, 0.95)
                
                if icterus_value == 1:
                    if "Bilirubin" in test_name:
                        test_value *= random.uniform(1.1, 1.5)
                
                if lipemia_value == 1:
                    if test_name in ["Kalsiyum", "Total Protein", "Trigliserid"]:
                        test_value *= random.uniform(0.8, 1.1)
                
                if test_name in ["Glukoz", "Kreatinin", "Sodyum", "Potasyum", "ALT", "LDH", "Trigliserid"]:
                    test_value = round(test_value, 1)
                else:
                    test_value = round(test_value, 2)
                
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

# Sayfa konfigürasyonu
st.set_page_config(
    page_title="Sentetik Hasta Verisi Üretici v1.1.0",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Başlık
st.title("🏥 Sentetik Hasta Verisi Üretici v1.1.0")
st.markdown("---")

# Sidebar - Parametreler
st.sidebar.header("⚙️ Parametreler")

# Hasta sayısı
num_patients = st.sidebar.slider(
    "Hasta Sayısı",
    min_value=10,
    max_value=200,
    value=50,
    step=10,
    help="Üretilecek hasta sayısını seçin"
)

# Sample sayısı
num_samples_per_patient = st.sidebar.slider(
    "Hasta Başına Sample Sayısı",
    min_value=1,
    max_value=5,
    value=2,
    step=1,
    help="Her hasta için üretilecek sample sayısını seçin"
)

# Anormal değer olasılığı
abnormal_probability = st.sidebar.slider(
    "Anormal Değer Olasılığı (%)",
    min_value=5,
    max_value=30,
    value=12,
    step=1,
    help="Test sonuçlarında anormal değer çıkma olasılığı"
)

# Interference seviyeleri
st.sidebar.subheader("🔬 Interference Seviyeleri")

hemolysis_prob = st.sidebar.slider(
    "Hemolysis Olasılığı (%)",
    min_value=0,
    max_value=50,
    value=15,
    step=5
)

icterus_prob = st.sidebar.slider(
    "Icterus Olasılığı (%)",
    min_value=0,
    max_value=30,
    value=8,
    step=2
)

lipemia_prob = st.sidebar.slider(
    "Lipemia Olasılığı (%)",
    min_value=0,
    max_value=25,
    value=6,
    step=2
)

# Test dağıtım seçeneği
st.sidebar.subheader("🧪 Test Dağıtım Seçeneği")

test_distribution = st.sidebar.radio(
    "Test Dağıtım Yöntemi",
    options=["Eşit Dağıtım", "Random Dağıtım"],
    index=0,
    help="Testlerin sample'lara nasıl dağıtılacağını seçin"
)

# Eşit dağıtım için ek seçenekler
if test_distribution == "Eşit Dağıtım":
    tests_per_sample = st.sidebar.slider(
        "Sample Başına Test Sayısı",
        min_value=1,
        max_value=11,
        value=11,
        step=1,
        help="Her sample'da kaç test olacağını belirleyin (maksimum 11)"
    )
else:
    tests_per_sample = 11  # Random dağıtımda tüm testler

# Ana içerik
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📊 Veri Üretimi")
    
    # Veri üretimi butonu
    if st.button("🚀 Sentetik Veri Üret", type="primary", use_container_width=True):
        with st.spinner("Sentetik hasta verisi üretiliyor..."):
            # Progress bar
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Veri üretimi
            status_text.text("Hasta bilgileri oluşturuluyor...")
            progress_bar.progress(25)
            
            # Test konfigürasyonlarını güncelle - v1.1.0 güncellemesi
            test_configs = {
                "ALT": {"unit": "U/L", "ref_min": 7, "ref_max": 56, "abnormal_prob": abnormal_probability/100},
                "Glukoz": {"unit": "mg/dL", "ref_min": 70, "ref_max": 100, "abnormal_prob": abnormal_probability/100},
                "Hemoglobin": {"unit": "g/dL", "ref_min": 12.0, "ref_max": 16.0, "abnormal_prob": abnormal_probability/100},
                "Kalsiyum": {"unit": "mg/dL", "ref_min": 8.5, "ref_max": 10.5, "abnormal_prob": abnormal_probability/100},
                "Kreatinin": {"unit": "mg/dL", "ref_min": 0.6, "ref_max": 1.2, "abnormal_prob": abnormal_probability/100},
                "LDH": {"unit": "U/L", "ref_min": 140, "ref_max": 280, "abnormal_prob": abnormal_probability/100},
                "Potasyum": {"unit": "mEq/L", "ref_min": 3.5, "ref_max": 5.0, "abnormal_prob": abnormal_probability/100},
                "Sodyum": {"unit": "mEq/L", "ref_min": 136, "ref_max": 145, "abnormal_prob": abnormal_probability/100},
                "Total Bilirubin": {"unit": "mg/dL", "ref_min": 0.3, "ref_max": 1.2, "abnormal_prob": abnormal_probability/100},
                "Total Protein": {"unit": "g/dL", "ref_min": 6.0, "ref_max": 8.3, "abnormal_prob": abnormal_probability/100},
                "Trigliserid": {"unit": "mg/dL", "ref_min": 50, "ref_max": 150, "abnormal_prob": abnormal_probability/100}
            }
            
            # Veri üretimi
            df = generate_synthetic_patient_data_with_config(
                num_patients, num_samples_per_patient, test_configs,
                hemolysis_prob/100, icterus_prob/100, lipemia_prob/100,
                test_distribution, tests_per_sample
            )
            
            status_text.text("Veri analizi yapılıyor...")
            progress_bar.progress(75)
            
            # Session state'e kaydet
            st.session_state['generated_data'] = df
            st.session_state['data_generated'] = True
            st.session_state['test_distribution'] = test_distribution
            st.session_state['tests_per_sample'] = tests_per_sample
            
            status_text.text("Veri başarıyla üretildi!")
            progress_bar.progress(100)
            
            # Başarı mesajı
            st.success(f"✅ {len(df)} satır veri başarıyla üretildi!")
            st.success(f"📊 {df['patient_id'].nunique()} hasta, {df['sample_id'].nunique()} sample")

with col2:
    st.subheader("📈 Hızlı İstatistikler")
    
    if 'data_generated' in st.session_state and st.session_state['data_generated']:
        df = st.session_state['generated_data']
        
        # Temel istatistikler
        st.metric("Toplam Hasta", df['patient_id'].nunique())
        st.metric("Toplam Sample", df['sample_id'].nunique())
        st.metric("Toplam Test", len(df))
        st.metric("Test Türleri", df['test_name'].nunique())
        
        # Anormal değer oranı
        abnormal_rate = (df['test_flag'] != 'N').sum() / len(df) * 100
        st.metric("Anormal Değer Oranı", f"{abnormal_rate:.1f}%")
        
        # Test dağıtım bilgisi
        if 'test_distribution' in st.session_state:
            st.metric("Test Dağıtımı", st.session_state['test_distribution'])
            if st.session_state['test_distribution'] == "Eşit Dağıtım":
                st.metric("Test/Sample", f"{st.session_state.get('tests_per_sample', 11)}")
    else:
        st.info("👆 Veri üretmek için yukarıdaki butona tıklayın")

# Veri görüntüleme
if 'data_generated' in st.session_state and st.session_state['data_generated']:
    st.markdown("---")
    
    # Tab seçimi
    tab1, tab2, tab3, tab4 = st.tabs(["📋 Veri Tablosu", "👥 Hasta Detayları", "📊 İstatistikler", "💾 İndirme"])
    
    df = st.session_state['generated_data']
    
    with tab1:
        st.subheader("📋 Üretilen Veri")
        
        # Filtreleme seçenekleri
        col1, col2, col3 = st.columns(3)
        
        with col1:
            selected_tests = st.multiselect(
                "Test Türü Seçin",
                options=df['test_name'].unique(),
                default=df['test_name'].unique()[:5]
            )
        
        with col2:
            flag_filter = st.selectbox(
                "Test Flag",
                options=['Tümü', 'Normal', 'Anormal'],
                index=0
            )
        
        with col3:
            max_rows = st.slider("Gösterilecek Satır Sayısı", 10, 1000, 100)
        
        # Filtreleme
        filtered_df = df.copy()
        
        if selected_tests:
            filtered_df = filtered_df[filtered_df['test_name'].isin(selected_tests)]
        
        if flag_filter == 'Normal':
            filtered_df = filtered_df[filtered_df['test_flag'] == 'N']
        elif flag_filter == 'Anormal':
            filtered_df = filtered_df[filtered_df['test_flag'] != 'N']
        
        # Tablo gösterimi
        st.dataframe(
            filtered_df.head(max_rows),
            use_container_width=True,
            height=400
        )
        
        st.info(f"Toplam {len(filtered_df)} satır gösteriliyor")
    
    with tab2:
        st.subheader("👥 Hasta Detayları")
        
        # Hasta seçimi
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Hasta arama ve seçimi
            search_term = st.text_input(
                "🔍 Hasta Ara",
                placeholder="Hasta ID girin (örn: P0001)",
                help="Hasta ID'sine göre arama yapın"
            )
            
            # Hasta listesi
            patients = df['patient_id'].unique()
            
            if search_term:
                # Arama terimine göre filtrele
                filtered_patients = [p for p in patients if search_term.upper() in p.upper()]
                if filtered_patients:
                    patients = filtered_patients
                else:
                    st.warning("Arama kriterine uygun hasta bulunamadı")
            
            selected_patient = st.selectbox(
                "Hasta Seçin",
                options=patients,
                index=0,
                help="Detaylarını görmek istediğiniz hastayı seçin"
            )
        
        with col2:
            # Hasta bilgileri
            patient_data = df[df['patient_id'] == selected_patient]
            patient_info = patient_data.iloc[0]
            
            st.metric("Yaş", patient_info['age'])
            st.metric("Cinsiyet", patient_info['gender'])
            st.metric("Sample Sayısı", patient_data['sample_id'].nunique())
            st.metric("Toplam Test", len(patient_data))
        
        # Seçilen hasta için sample'lar
        st.write("### 📊 Sample Listesi")
        
        # Sample sıralama seçeneği
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.write("Sample'ları seçin:")
        
        with col2:
            sort_option = st.selectbox(
                "Sıralama",
                options=["Zaman", "Sample ID"],
                index=0,
                help="Sample'ları nasıl sıralamak istediğinizi seçin"
            )
        
        samples = patient_data['sample_id'].unique()
        
        # Sıralama uygula
        if sort_option == "Zaman":
            # Zaman sırasına göre sırala
            sample_times = []
            for sample_id in samples:
                time_str = patient_data[patient_data['sample_id'] == sample_id]['sample_lab_admission_time'].iloc[0]
                sample_times.append((sample_id, time_str))
            sample_times.sort(key=lambda x: x[1])
            samples = [x[0] for x in sample_times]
        else:
            # Sample ID'ye göre sırala
            samples = sorted(samples)
        
        # Sample listesi widget'ı
        st.write("**Sample'lar:**")
        
        # Sample filtreleme
        col1, col2 = st.columns([2, 1])
        
        with col1:
            filter_abnormal = st.checkbox("Sadece Anormal Testleri Olan Sample'lar", value=False)
            filter_interference = st.checkbox("Sadece Yüksek Interference'ı Olan Sample'lar", value=False)
        
        with col2:
            st.write("")  # Boşluk
        
        # Sample bilgilerini hazırla
        sample_options = []
        sample_info = {}
        
        for sample_id in samples:
            sample_data = patient_data[patient_data['sample_id'] == sample_id]
            sample_time = sample_data['sample_lab_admission_time'].iloc[0]
            test_count = len(sample_data)
            hemolysis = sample_data['hemolysis_value'].iloc[0]
            icterus = sample_data['icterus_value'].iloc[0]
            lipemia = sample_data['lipemia_value'].iloc[0]
            abnormal_count = (sample_data['test_flag'] != 'N').sum()
            
            # Filtreleme kontrolü
            include_sample = True
            
            if filter_abnormal and abnormal_count == 0:
                include_sample = False
            
            if filter_interference and max(hemolysis, icterus, lipemia) == 0:
                include_sample = False
            
            if include_sample:
                # Sample seçenek metni - daha okunabilir format
                time_short = sample_time.split(' ')[0]  # Sadece tarih kısmı
                abnormal_indicator = "🔴" if abnormal_count > 0 else "⚪"
                interference_indicator = "⚠️" if max(hemolysis, icterus, lipemia) == 1 else "✅"
                
                option_text = f"🔬 {sample_id} | {time_short} | Test: {test_count} | {abnormal_indicator} Anormal: {abnormal_count} | {interference_indicator} H:{hemolysis} I:{icterus} L:{lipemia}"
                sample_options.append(option_text)
                sample_info[option_text] = sample_id
        
        # Filtreleme sonucu bilgisi
        if filter_abnormal or filter_interference:
            st.info(f"Filtreleme sonucu: {len(sample_options)} sample bulundu")
        
        # Sample seçimi
        if sample_options:
            selected_option = st.selectbox(
                "Sample Seçin",
                options=sample_options,
                index=0,
                help="Detaylarını görmek istediğiniz sample'ı seçin"
            )
        else:
            st.warning("Filtreleme kriterlerine uygun sample bulunamadı")
            selected_option = None
        
        # Seçilen sample'ı al
        if selected_option:
            selected_sample = sample_info[selected_option]
        else:
            selected_sample = None
        
        # Seçilen sample'ın detayları
        if selected_sample:
            sample_data = patient_data[patient_data['sample_id'] == selected_sample]
            
            # Sample bilgileri ve test sonuçları yan yana
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.write("#### 🔬 Sample Bilgileri")
                
                # Sample temel bilgileri
                st.metric("Test Sayısı", len(sample_data))
                
                hemolysis = sample_data['hemolysis_value'].iloc[0]
                st.metric("Hemolysis", f"{hemolysis}/1")
                
                icterus = sample_data['icterus_value'].iloc[0]
                st.metric("Icterus", f"{icterus}/1")
                
                lipemia = sample_data['lipemia_value'].iloc[0]
                st.metric("Lipemia", f"{lipemia}/1")
                
                # Sample zamanı
                sample_time = sample_data['sample_lab_admission_time'].iloc[0]
                st.write(f"**Zaman:** {sample_time}")
                
                # Test flag özeti
                flag_counts = sample_data['test_flag'].value_counts()
                st.write("**Test Flag Özeti:**")
                for flag, count in flag_counts.items():
                    if flag == 'H':
                        st.write(f"🔴 Yüksek: {count}")
                    elif flag == 'L':
                        st.write(f"🟢 Düşük: {count}")
                    else:
                        st.write(f"⚪ Normal: {count}")
            
            with col2:
                st.write("#### 🧪 Test Sonuçları")
                
                # Test sonuçları tablosu
                test_results = sample_data[['test_name', 'test_value', 'test_flag', 'reference_min', 'reference_max']].copy()
                test_results.columns = ['Test Adı', 'Değer', 'Flag', 'Ref. Min', 'Ref. Max']
                
                # Flag renklendirme
                def highlight_flags(val):
                    if val == 'H':
                        return 'background-color: #ffcccc'  # Kırmızı
                    elif val == 'L':
                        return 'background-color: #ccffcc'  # Yeşil
                    else:
                        return 'background-color: #f0f0f0'  # Gri
                
                styled_results = test_results.style.map(highlight_flags, subset=['Flag'])
                st.dataframe(styled_results, use_container_width=True)
                
                # Test değerleri grafiği
                st.write("**Test Değerleri Dağılımı**")
                st.bar_chart(test_results.set_index('Test Adı')['Değer'])
    
    with tab3:
        st.subheader("📊 Detaylı İstatistikler")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Test Dağılımı**")
            test_counts = df['test_name'].value_counts()
            st.bar_chart(test_counts)
            
            st.write("**Test Flag Dağılımı**")
            flag_counts = df['test_flag'].value_counts()
            st.bar_chart(flag_counts)
        
        with col2:
            st.write("**Interference Dağılımı**")
            
            interference_data = pd.DataFrame({
                'Hemolysis': df['hemolysis_value'].value_counts().sort_index(),
                'Icterus': df['icterus_value'].value_counts().sort_index(),
                'Lipemia': df['lipemia_value'].value_counts().sort_index()
            })
            
            st.bar_chart(interference_data)
            
            st.write("**Yaş Dağılımı**")
            age_counts = df.groupby('patient_id')['age'].first().value_counts().sort_index()
            st.bar_chart(age_counts)
            
            # Test dağıtım analizi
            if 'test_distribution' in st.session_state and st.session_state['test_distribution'] == "Eşit Dağıtım":
                st.write("**Test/Sample Dağılımı**")
                test_per_sample = df.groupby('sample_id')['test_name'].nunique()
                st.bar_chart(test_per_sample.value_counts().sort_index())
    
    with tab4:
        st.subheader("💾 Veri İndirme")
        
        # İndirme seçenekleri
        col1, col2 = st.columns(2)
        
        with col1:
            # CSV indirme
            csv_data = df.to_csv(index=False, encoding='utf-8-sig')
            
            st.download_button(
                label="📥 CSV Dosyasını İndir",
                data=csv_data,
                file_name=f"synthetic_patient_data_v1.1.0_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        with col2:
            # Excel indirme
            excel_buffer = io.BytesIO()
            
            # Excel writer ile yazma
            with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
                # Ana veri sayfası
                df.to_excel(writer, sheet_name='Hasta_Verileri', index=False)
                
                # İstatistik sayfası
                stats_data = {
                    'Metrik': ['Toplam Hasta', 'Toplam Sample', 'Toplam Test', 'Test Türü Sayısı', 'Anormal Değer Oranı (%)', 'Test Dağıtım Yöntemi', 'Sample Başına Test Sayısı'],
                    'Değer': [
                        df['patient_id'].nunique(),
                        df['sample_id'].nunique(),
                        len(df),
                        df['test_name'].nunique(),
                        round((df['test_flag'] != 'N').sum() / len(df) * 100, 1),
                        st.session_state.get('test_distribution', 'Bilinmiyor'),
                        st.session_state.get('tests_per_sample', 11)
                    ]
                }
                stats_df = pd.DataFrame(stats_data)
                stats_df.to_excel(writer, sheet_name='İstatistikler', index=False)
                
                # Test dağılımı sayfası
                test_dist = df['test_name'].value_counts().reset_index()
                test_dist.columns = ['Test Adı', 'Test Sayısı']
                test_dist.to_excel(writer, sheet_name='Test_Dağılımı', index=False)
                
                # Interference analizi sayfası
                interference_data = pd.DataFrame({
                    'Hemolysis': df['hemolysis_value'].value_counts().sort_index(),
                    'Icterus': df['icterus_value'].value_counts().sort_index(),
                    'Lipemia': df['lipemia_value'].value_counts().sort_index()
                }).fillna(0)
                interference_data.to_excel(writer, sheet_name='Interference_Analizi', index=True)
                
                # Test dağıtım analizi sayfası
                if st.session_state.get('test_distribution') == "Eşit Dağıtım":
                    test_per_sample = df.groupby('sample_id')['test_name'].nunique().reset_index()
                    test_per_sample.columns = ['Sample ID', 'Test Sayısı']
                    test_per_sample.to_excel(writer, sheet_name='Test_Dağıtım_Analizi', index=False)
                    
                    # Sample başına test dağılımı
                    test_distribution_summary = test_per_sample['Test Sayısı'].value_counts().sort_index().reset_index()
                    test_distribution_summary.columns = ['Test Sayısı', 'Sample Sayısı']
                    test_distribution_summary.to_excel(writer, sheet_name='Sample_Test_Dağılımı', index=False)
                
                # Hasta detayları sayfası
                patient_summary = df.groupby('patient_id').agg({
                    'age': 'first',
                    'gender': 'first',
                    'sample_id': 'nunique',
                    'test_name': 'count',
                    'test_flag': lambda x: (x != 'N').sum(),
                    'hemolysis_value': 'mean',
                    'icterus_value': 'mean',
                    'lipemia_value': 'mean'
                }).round(2)
                
                patient_summary.columns = ['Yaş', 'Cinsiyet', 'Sample Sayısı', 'Toplam Test', 'Anormal Test', 'Ort. Hemolysis', 'Ort. Icterus', 'Ort. Lipemia']
                patient_summary.to_excel(writer, sheet_name='Hasta_Özeti', index=True)
            
            excel_buffer.seek(0)
            
            st.download_button(
                label="📊 Excel Dosyasını İndir",
                data=excel_buffer.getvalue(),
                file_name=f"synthetic_patient_data_v1.1.0_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )
        
        # Veri özeti
        st.write("**Veri Özeti:**")
        st.write(f"- Toplam satır: {len(df)}")
        st.write(f"- Hasta sayısı: {df['patient_id'].nunique()}")
        st.write(f"- Sample sayısı: {df['sample_id'].nunique()}")
        st.write(f"- Test türü sayısı: {df['test_name'].nunique()}")
        st.write(f"- Anormal değer oranı: {(df['test_flag'] != 'N').sum() / len(df) * 100:.1f}%")

# Yardım bölümü
with st.expander("ℹ️ Kullanım Kılavuzu"):
    st.markdown("""
    ### 🏥 Sentetik Hasta Verisi Üretici v1.1.0
    
    Bu uygulama gerçekçi hasta laboratuvar verileri üretir.
    
    **Özellikler:**
    - 🧬 11 farklı laboratuvar testi (v1.1.0 güncellemesi)
    - 🔬 Interference değerleri (hemolysis, icterus, lipemia)
    - 📊 Gerçekçi referans aralıkları
    - 📈 Görselleştirme ve analiz araçları
    
    **Kullanım:**
    1. Sol panelden parametreleri ayarlayın
    2. "Sentetik Veri Üret" butonuna tıklayın
    3. Üretilen veriyi tablolarda inceleyin
    4. Grafiklerle analiz yapın
    5. CSV dosyasını indirin
    
    **Test Türleri (v1.1.0):**
    - ALT, Glukoz, Hemoglobin, Kalsiyum, Kreatinin
    - LDH, Potasyum, Sodyum, Total Bilirubin
    - Total Protein, Trigliserid
    """)

# Versiyon bilgisi
st.sidebar.markdown("---")
st.sidebar.markdown("**Versiyon:** v1.1.0")
st.sidebar.markdown("**Güncelleme:** Yeni test türleri eklendi")

