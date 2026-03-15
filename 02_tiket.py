# Inisialisasi total
total = 0

# Input data
tiket1 = int(input("Usia tiket 1: "))
tiket2 = int(input("Usia tiket 2: "))
tiket3 = int(input("Usia tiket 3: "))

# Logika Tiket 1
if tiket1 <= 12:
    harga1 = 10000
elif tiket1 <= 17:
    harga1 = 15000
elif tiket1 <= 59:
    harga1 = 25000
else:
    harga1 = 0

# Logika Tiket 2 (Lakukan hal yang sama untuk tiket 2)
if tiket2 <= 12:
    harga2 = 10000
elif tiket2 <= 17:
    harga2 = 15000
elif tiket2 <= 59:
    harga2 = 25000
else:
    harga2 = 0

# Logika Tiket 3 (Lakukan hal yang sama untuk tiket 3)
if tiket3 <= 12:
    harga3 = 10000
elif tiket3 <= 17:
    harga3 = 15000
elif tiket3 <= 59:
    harga3 = 25000
else:
    harga3 = 0

# Hitung Total
total = harga1 + harga2 + harga3
print(f"Total harga yang harus dibayar: Rp{total}")