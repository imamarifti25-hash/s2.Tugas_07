Usia = int (input("Masukan Usia : "))
Film = str (input ("Masukan Movie :"))

a = "Remaja"
b = "Dewasa"
c = "Bebas"

if Usia >= 13 and Film == a:
    print ("Bisa menonton")

elif Usia >= 18 and Film == b:
    print ("Boleh menonton")
    
elif Film == c :
    print ("Boleh menonton")

else :
    print("Tidak boleh metonton")