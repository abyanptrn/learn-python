# input password dengan batas max percobaan

password_benar = "python123"
percobaan = 0 # setiap percobaan gagal, nilai nya akan bertambah 1
max_percobaan = 3

while percobaan < max_percobaan:
    password = input("Masukkan password : ")
    percobaan += 1 # menambah nilai di variable "percobaan" tiap kali coba login

    if password == password_benar:
        print("Login berhasil! Halo admin")
        break

    else:
        print(f"Password salah, coba lagi, sisa percobaan {max_percobaan - percobaan}")

else:
    print("Terlalu banyak percobaan gagal")
