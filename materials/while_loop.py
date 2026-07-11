# kode basic while loop
angka = 1
while angka <= 5:
    print(angka)
    angka += 1 # angka = angka + 1

# contoh while di login
password = ""

while password != "123":
    password = input("Masukkan Password: ")
    if password != "123":
        print("Password Salah!")

# print("Login berhasil!") 

# coba-coba (just for learn)
# password = "12345"

# while password != "12345":
#     password = input("Masukkan Password: ")
#     if password != "12345":
#         print("Password Salah!")

# print("Login berhasil!") # ga bisa pakai ini, malah langsung berhasil login