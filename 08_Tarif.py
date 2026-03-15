# TARIF PERJALANAN
jarak = input("Jarak Tujuan (angka saja, misal 5): ")

# Pastikan input diubah ke angka (float) agar bisa dibandingkan
jarak = float(jarak)

if jarak == 5:
    tarif = 5000
elif 6 <= jarak <= 10:
    tarif = 4000
elif jarak > 10:
    tarif = 3000
else:
    tarif = 0 # Tarif default jika di bawah 5km atau input lain
print (f"Jarak anda: {jarak} km")
print(f"Tarif perjalanan Anda adalah: Rp{tarif:,.2f}")