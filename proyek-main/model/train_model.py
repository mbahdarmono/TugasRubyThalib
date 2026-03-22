import kagglehub
import pandas as pd
import re
import os
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder

def clean_salary(row):
    salary_str = row['salary']
    if pd.isna(salary_str): return 0
    
    # 1. Ekstrak angka (Hilangkan titik dan Rp)
    numbers = re.findall(r'\d+', str(salary_str).replace('.', ''))
    numbers = [float(n) for n in numbers]
    res = (numbers[0] + numbers[1]) / 2 if len(numbers) >= 2 else (numbers[0] if numbers else 0)
    
    # 2. Metadata untuk pengecekan logika
    job = str(row['job_title']).lower()
    exp = str(row['experience_level']).lower()
    lvl = str(row['career_level']).lower()

    # --- LOGIKA PENGEREM (HEURISTIC NORMALIZATION) ---
    
    # A. Jika angka > 100 Juta, otomatis anggap Tahunan -> Bagi 12
    if res > 100000000:
        res = res / 12

    # B. Pengerem Spesifik IT (Developer/Engineer)
    # Junior/1 thn exp di Indonesia sangat jarang > 15jt. Jika > 15jt, kemungkinan tahunan.
    if any(x in job for x in ['developer', 'engineer', 'programmer', 'analyst']):
        if ('1 tahun' in exp or 'lulusan baru' in lvl) and res > 15000000:
            res = res / 12

    # C. Pengerem Retail/Service/Staff (Barista, Admin, Security, dkk)
    # Posisi ini hampir tidak mungkin > 10jt sebulan untuk level awal.
    low_range_jobs = ['barista', 'security', 'admin', 'staff', 'staf', 'pelayan', 'kasir', 'driver']
    if any(x in job for x in low_range_jobs):
        if res > 10000000:
            res = res / 12

    # D. Koreksi UMR (Batas Bawah)
    # Jika hasil cleaning terlalu kecil (dibawah 1.5jt), kita set ke standar layak 3jt
    if res < 1500000:
        res = 3000000

    return res

print("⏳ Mendownload dataset terbaru...")
path = kagglehub.dataset_download("canggih/jog-description-and-salary-in-indonesia")
csv_file = [os.path.join(r, f) for r, d, fs in os.walk(path) for f in fs if f.endswith('.csv')][0]

print(f"✅ Membaca data dari: {csv_file}")
df = pd.read_csv(csv_file, sep='|', on_bad_lines='skip', engine='python')

# --- DATA CLEANING: Hapus "Tidak terspesifikasi" ---
cols = ['job_title', 'location', 'career_level', 'experience_level', 'education_level']
for c in cols:
    df = df[~df[c].astype(str).str.contains('Tidak terspesifikasi|n/a|Not Specified', case=False, na=True)]

# Jalankan fungsi pembersihan gaji
df['salary_clean'] = df.apply(clean_salary, axis=1)

# --- FILTER PEKERJAAN ---
# Ambil 100 pekerjaan terpopuler agar Barista & Developer tetap ada
top_jobs = df['job_title'].value_counts().nlargest(100).index
df = df[df['job_title'].isin(top_jobs)].copy()

# Filter Gaji Akhir (Range 2 Juta - 50 Juta per bulan)
df = df[(df['salary_clean'] >= 2000000) & (df['salary_clean'] <= 50000000)].copy()

# --- ENCODING ---
encoders = {}
for c in cols:
    le = LabelEncoder()
    df[c] = le.fit_transform(df[c].astype(str))
    encoders[c] = le

# --- TRAINING AI ---
print(f"🧠 AI sedang belajar dari {len(df)} data lowongan kerja...")
X = df[cols]
y = df['salary_clean']
model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X, y)

# --- SIMPAN HASIL ---
os.makedirs('model', exist_ok=True)
joblib.dump(model, "model/salary_model.pkl")
joblib.dump(encoders, "model/encoders.pkl")

print("-" * 30)
print(f"🎉 SELESAI! Model telah diperbarui.")
print(f"📊 Jumlah data terlatih: {len(df)} baris.")
print(f"📍 Lokasi file: model/salary_model.pkl")
print("-" * 30)