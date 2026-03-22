# Gunakan image Python yang ringan
FROM python:3.10-slim

# Set folder kerja di dalam container
WORKDIR /app

# Copy requirements dan install library
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy seluruh file proyek ke dalam container
COPY . .

# Buat folder model dan database agar tidak error saat running
RUN mkdir -p model database

# Expose port untuk FastAPI (8000) dan Streamlit (8501)
EXPOSE 8000
EXPOSE 8501

# Karena kita butuh menjalankan dua proses, kita gunakan script shell sederhana
# Atau dalam kasus tugas, kita fokus jalankan API-nya dulu sebagai core.
# Namun, cara terbaik untuk dua layanan adalah Docker Compose (lihat langkah 2).
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]