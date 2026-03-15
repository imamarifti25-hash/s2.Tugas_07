nilai = int (input ("Masukan Nilai :"))
gaji_ortu = int (input ("Masukan Penghasilan Orang Tua :"))

if nilai >= 90 and gaji_ortu <= 5000:
    print ("Mendapat Beasiswa Penuh")

elif nilai >= 85 and gaji_ortu <= 8000:
    print ("Mendapat Beasiswa 50%")

else:
    print ("Tidak Mendapat Beasiswa")