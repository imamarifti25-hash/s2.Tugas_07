#KATEGORI USIA
u = int (input ("MAsukan Usia"))

if u >= 0 and u <= 12:
    print ("Anak - Anak")
    
elif u >= 13 and u >= 17:
    print ("Remaja")
    
elif u >= 18 and u >= 59:
    print ("Dewasa")
    
elif u > 60 :
    print ("Lansia")
else:
    print ("Usia Tidak Valid")