import streamlit as st
import requests
import os

# --- KONFIGURASI NETWORK ---
# Jika jalan di Docker, dia pakai 'http://backend:8000' (dari docker-compose)
# Jika jalan lokal (streamlit run), dia pakai 'http://localhost:8000'
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(
    page_title="Indonesia Salary Predictor",
    page_icon="💰",
    layout="wide"
)

# Custom CSS untuk mempercantik tampilan
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("💰 Indonesia Salary Predictor")
st.markdown("Pilih profil pekerjaan untuk melihat estimasi gaji rata-rata yang realistis di pasar kerja Indonesia.")

# --- AMBIL METADATA DARI API ---
@st.cache_data(ttl=3600) # Simpan cache selama 1 jam biar gak request terus
def get_metadata():
    try:
        response = requests.get(f"{BACKEND_URL}/metadata", timeout=5)
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        return None
    return None

meta = get_metadata()

if not meta:
    st.error(f"❌ **Gagal terhubung ke API di {BACKEND_URL}**")
    st.info("💡 **Tips:** Jika menggunakan Docker, pastikan container 'backend' sudah running. Jika Lokal, pastikan sudah menjalankan 'uvicorn app:app'.")
    st.stop()

# --- FORM INPUT ---
with st.form("main_form"):
    st.subheader("📝 Profil Pekerjaan")
    
    # Baris 1: Pekerjaan & Lokasi
    r1_c1, r1_c2 = st.columns(2)
    with r1_c1:
        job = st.selectbox("🛠️ Jenis Pekerjaan", meta['job_title'])
    with r1_c2:
        loc = st.selectbox("📍 Lokasi", meta['location'])
    
    # Baris 2: Level, Pengalaman, Pendidikan
    r2_c1, r2_c2, r2_c3 = st.columns(3)
    with r2_c1:
        car = st.selectbox("💼 Level Karier", meta['career_level'])
    with r2_c2:
        exp = st.selectbox("⏳ Pengalaman Kerja", meta['experience_level'])
    with r2_c3:
        edu = st.selectbox("🎓 Pendidikan Terakhir", meta['education_level'])
    
    st.markdown("<br>", unsafe_allow_html=True)
    submit = st.form_submit_button("🔥 CEK ESTIMASI GAJI")

# --- PROSES PREDIKSI ---
if submit:
    payload = {
        "job_title": job,
        "location": loc,
        "career_level": car,
        "experience_level": exp,
        "education_level": edu
    }
    
    with st.spinner('Sedang menghitung estimasi terbaik...'):
        try:
            response = requests.post(f"{BACKEND_URL}/predict", json=payload)
            if response.status_code == 200:
                res = response.json()
                
                st.divider()
                st.success(f"### ✅ Hasil Estimasi untuk {job}")
                
                # Menampilkan Hasil dalam dua kolom Metric
                col_m, col_y = st.columns(2)
                with col_m:
                    st.metric(
                        label="Estimasi Gaji Bulanan", 
                        value=res['monthly']['fmt']
                    )
                with col_y:
                    st.metric(
                        label="Estimasi Gaji Tahunan (Gross)", 
                        value=res['yearly']['fmt']
                    )
                
                st.info("💡 **Informasi:** Angka ini adalah nilai rata-rata pasar yang sudah dinormalisasi dari data anomali gaji tahunan.")
                st.balloons()
            else:
                st.error("Terjadi kesalahan pada server saat memproses prediksi.")
        except Exception as e:
            st.error(f"Koneksi ke API terputus: {e}")