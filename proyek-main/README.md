# 💰 Indonesia Salary Predictor (AI-Powered)

> 🤖 Sistem cerdas prediksi gaji di Indonesia berbasis Machine Learning dengan integrasi FastAPI, Docker, dan Streamlit.

<p align="center">
  <a href="#-fitur-utama">Fitur</a> •
  <a href="#-teknologi">Teknologi</a> •
  <a href="#-instalasi">Instalasi</a> •
  <a href="#-api-spec">API Spec</a> •
  <a href="#-struktur-proyek">Struktur</a>
</p>

---

## 📌 Deskripsi Proyek

Proyek ini mengimplementasikan sistem cerdas untuk memprediksi estimasi gaji di Indonesia berdasarkan profil profesional seseorang. Dibangun sebagai tugas akhir **Pyhton for Programming** dari rubythalib.ai .

- 🧠 **Model Regresi:** Random Forest untuk estimasi gaji yang akurat.
- 🔌 **REST API:** FastAPI untuk layanan prediksi real-time.
- 🧹 **Heuristic Cleaning:** Normalisasi otomatis data gaji bulanan/tahunan.
- 🐳 **Containerization:** Docker untuk deployment yang konsisten.
- 🎨 **Interactive UI:** Streamlit dashboard dengan dropdown dinamis dari metadata API.

---

## 🚀 Fitur Utama

| Fitur | Deskripsi |
|-------|-----------|
| 🤖 **ML Model** | Estimasi gaji menggunakan *Random Forest Regressor* (`.pkl`). |
| 🧹 **Heuristic Cleaning** | Deteksi & normalisasi otomatis gaji bulanan vs tahunan. |
| 🔗 **REST API** | Endpoint `POST /predict` dengan FastAPI untuk prediksi real-time. |
| 🐳 **Dockerized** | Backend dalam container Docker, siap deploy tanpa konflik dependensi. |
| 🎛️ **Dynamic Dashboard** | UI Streamlit dengan dropdown dinamis yang mengambil metadata dari API. |

---

## 🛠️ Teknologi

- **Backend:** Python 3.10+, FastAPI, Pydantic, Uvicorn
- **Data & ML:** Scikit-Learn, Pandas, Joblib
- **Frontend:** Streamlit
- **Container:** Docker & Docker Compose

---

## ⚠️ Catatan: Heuristic Normalization (Data Cleaning)

> [!WARNING]
> **Penting:** Dataset pasar kerja sering mengandung *noise* seperti tercampurnya satuan gaji bulanan dan tahunan.
>
> **Mekanisme:** Sistem menerapkan **Heuristic Normalization** — nilai akan otomatis dibagi **12** jika mendeteksi anomali logis (contoh: Gaji Barista > Rp 15.000.000 atau Gaji IT Staff > Rp 100.000.000).
>
> **Tujuan:** Memastikan hasil prediksi tetap **logis** dan sesuai rata-rata pasar kerja Indonesia, bukan sekadar mengikuti angka mentah dari dataset yang mungkin salah input.

---

## ⚙️ Instalasi & Menjalankan Aplikasi

### 🐳 Opsi 1: Docker Compose (Direkomendasikan)

```bash
# 1. Clone repository
git clone https://github.com/username/indonesian-salary-predictor.git
cd indonesian-salary-predictor

# 2. Build dan jalankan seluruh layanan
docker-compose up --build
```

🔗 **Akses Aplikasi:**
- 🎨 **Dashboard:** [http://localhost:8501](http://localhost:8501)
- 📚 **API Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)

### 💻 Opsi 2: Local Development (Tanpa Docker)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Latih model
python model/train_model.py

# 3. Jalankan Backend (Terminal 1)
uvicorn app:app --reload

# 4. Jalankan Frontend (Terminal 2)
streamlit run dashboard.py
```

---

## 📄 API Specification

### Endpoint Prediksi
```http
POST /predict
Content-Type: application/json
```

**Request Body:**
```json
{
  "job_title": "Android Developer",
  "location": "Karawang",
  "career_level": "Pegawai (non-manajemen & non-supervisor)",
  "experience_level": "1 tahun",
  "education_level": "Sarjana (S1)"
}
```

**Success Response (200 OK):**
```json
{
  "monthly": {
    "val": 12836250.0,
    "fmt": "Rp 12.836.250"
  },
  "yearly": {
    "val": 154035000.0,
    "fmt": "Rp 154.035.000"
  }
}
```

**Response Schema:**

| Field | Type | Deskripsi |
|-------|------|-----------|
| `monthly.val` | float | Estimasi gaji dalam format angka (bulanan) |
| `monthly.fmt` | string | Estimasi gaji dalam format Rupiah (bulanan) |
| `yearly.val` | float | Estimasi gaji dalam format angka (tahunan) |
| `yearly.fmt` | string | Estimasi gaji dalam format Rupiah (tahunan) |

---

## 📁 Struktur Proyek

```text
indonesian-salary-predictor/
│
├── 📁 model/
│   ├── train_model.py      # Script data cleaning & training model
│   ├── salary_model.pkl    # Model Random Forest Regressor yang sudah dilatih
│   └── encoders.pkl        # Label Encoder untuk fitur kategorikal
│
├── 📁 database/
│   └── salary_logs.db      # SQLite database untuk logging prediksi
│
├── app.py                  # Entry point Backend (FastAPI)
├── dashboard.py            # Entry point Frontend (Streamlit)
├── requirements.txt        # Daftar dependensi Python
├── Dockerfile              # Konfigurasi Docker image
├── docker-compose.yaml     # Orkestrasi multi-container
└── README.md               # Dokumentasi proyek
```

---

## 📊 Contoh Interpretasi Hasil

| Jenis Pekerjaan | Lokasi | Pengalaman | Estimasi/Bulan | Keterangan |
|----------------|--------|------------|----------------|------------|
| Barista | Aceh | 1 Tahun | ± Rp 3.421.250 | Sesuai UMK & Sektor Jasa |
| Android Developer | Karawang | 1 Tahun | ± Rp 12.836.250 | Sektor Tech & Kawasan Industri |
| Data Analyst | Jakarta | 3 Tahun | ± Rp 18.500.000 | Area Jabodetabek, Mid-Level |
| HR Staff | Surabaya | Fresh Graduate | ± Rp 5.750.000 | Entry Level, Non-Manajemen |

---

## 🧪 Pengujian API dengan cURL

```bash
# Test prediksi gaji Android Developer di Karawang
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "job_title": "Android Developer",
    "location": "Karawang",
    "career_level": "Pegawai (non-manajemen & non-supervisor)",
    "experience_level": "1 tahun",
    "education_level": "Sarjana (S1)"
  }'
```

---

## 🛑 Menghentikan Aplikasi

### Menghentikan Docker Container
```bash
# Stop semua layanan via docker-compose
docker-compose down

# Hapus volume (opsional, untuk reset database)
docker-compose down -v
```

### Menghentikan Proses Lokal
Tekan `Ctrl + C` pada terminal tempat `uvicorn` atau `streamlit` berjalan.

---

## 📄 Lisensi & Penulis

Proyek ini dibuat untuk tugas akhir **Pyhton for Programming** dari rubythalib.ai .

> 💡 **Disclaimer:** Hasil prediksi bersifat estimasi statistik berdasarkan data historis. Gaji aktual dapat bervariasi tergantung negosiasi, benefit, kinerja, dan kebijakan perusahaan.

