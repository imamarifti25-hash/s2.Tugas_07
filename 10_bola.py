nomor = int(input("Masukkan nomor punggung: "))

if nomor % 2 == 0:
    print("Posisi: Target Attacker")

    if 50 <= nomor <= 100:
        print("Berhak menjadi Captain Team")

if nomor % 2 != 0:
    print("Posisi: Defender")

    if nomor > 90:
        print("Posisi tambahan: Playmaker")

    if nomor % 3 == 0 and nomor % 5 == 0:
        print("Posisi tambahan: Keeper")