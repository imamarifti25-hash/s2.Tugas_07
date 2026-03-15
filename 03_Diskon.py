usia = int(input ("Masukan Usia :"))
harga = int(input("Masukan Harga :"))

if usia <= 12 :
    diskon = harga * 0.05
elif usia >= 60:
    diskon = harga * 0.03
else:
    diskon = 0
    
Total = harga - diskon 

print (f" Harga Makanan kamu : Rp", Total)