# 1. Input data dari user
jenis_kendaraan = str(input("Apa jenis kendaraan anda (mobil/motor): ")).lower()
lama_parkir = int(input("Berapa lama kamu parkir (jam): "))

# 2. Logika penentuan tarif dasar
if jenis_kendaraan == "mobil":
    tarif_per_jam = 5000
elif jenis_kendaraan == "motor":
    tarif_per_jam = 2000
else:
    tarif_per_jam = 0
    print("Jenis kendaraan tidak dikenal.")

# 3. Logika perhitungan total biaya
# Contoh: Jika parkir lebih dari 5 jam, bisa diberikan tarif tetap atau perhitungan khusus
if lama_parkir >= 5:
    total_biaya = 10000  # Tarif flat jika parkir lama (sesuai kode awalmu)
else:
    # Rumus: tarif dasar + (jam tambahan * biaya jam tambahan)
    # Di sini kita buat sederhana: tarif per jam dikali lama parkir
    total_biaya = tarif_per_jam * lama_parkir

# 4. Output hasil
print("-" * 30)
print(f"Jenis Kendaraan : {jenis_kendaraan}")
print(f"Lama Parkir     : {lama_parkir} jam")
print(f"Total Biaya     : Rp {total_biaya}")