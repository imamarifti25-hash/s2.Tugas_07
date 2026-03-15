belanja = int(input("masukan total belanja = "))
if belanja >= 500000:
    diskon = 0.20 * belanja
elif belanja >= 250000:
    diskon = 0.10 * belanja
else :
    diskon = 0
    
bayar = belanja - diskon
 
print ("total belanja: Rp", belanja)
print ("jumlah diskon: Rp", diskon)
print ("yang harus di bayar total: Rp",bayar)