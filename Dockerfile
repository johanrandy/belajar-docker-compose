
# Menggunakan Python versi 3.12
FROM python:3.12-slim

# Menentukan folder kerja di dalam container
WORKDIR /app

# Menyalin daftar library
COPY requirements.txt .

# Menginstal library Python
RUN pip install --no-cache-dir -r requirements.txt

# Menyalin seluruh file proyek
COPY . .

# Membuka port aplikasi
EXPOSE 5000

# Menjalankan aplikasi Flask
CMD ["python", "app.py"]
