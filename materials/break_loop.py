# contoh penggunaan break
angka_rahasia = 7

while True:
    angka_tebakan = int(input("Masukkan angka tebakan 1-10 : "))
    if angka_tebakan == angka_rahasia:
        print("Anda benar! 🤯")
        break

    else:
        print("Tebakan anda salah 😵, coba lagi")
