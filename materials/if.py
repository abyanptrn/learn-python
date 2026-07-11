angka = int(input("Masukkan angka: "))

if angka > 0:
    print(f"Angka {angka} adalah angka positif")

if angka < 0:
    print(f"Angka {angka} adalah angka negatif")

if angka == 0:
    print(f"Angka {angka} adalah 0")

# IF-ELSE
nilai = int(input("Masukkan nilai: "))

if nilai >= 85:
    print("nilai nya KKM, anda lulus")

else:
    print("nilai nya ga KKM, anda ga lulus")

# ELIF
nilai = int(input("Masukkan nilai:"))

if nilai >= 90:
    print("Grade A")

elif nilai >= 80:
    print("Grade B")

elif nilai >= 70:
    print("Grade C")

else:
    print("Grade D")

# operator logika dan if-else

umur = int(input("Masukkan umur:"))
punya_sim = input("Apakah punya SIM? (ya/tidak) ")

if umur >= 17 and punya_sim == "ya":
    print("kamu boleh berkendara")

else:
    print("kamu tidak boleh berkendara")

# NESTED IF
username = input("Username: ")
password = input("Password: ")

if username == "admin":
    if password == "123":
        print("Login berhasil")
        print("Selamat datang admin")
    
    else:
        print("Password salah")

else:
    print("Username tidak ditemukan")

# MATCH CASE
hari = input("Masukkan hari: ").lower()

match hari:
    case "senin" | "selasa" | "rabu" | "kamis" | "jumat":
        print("Hari kerja")
    
    case "sabtu" | "minggu":
        print("Hari libur")

    case _:
        print("nama hari tidak valid")

# sebenarnya bisa pakai elif dan or, tapi kode ribet dan susah dibaca

# CONDITIONAL EXPRESSION (TERNARY OPERATOR)
angka = int(input("Masukkan angka: "))

# kalau pakai if else biasa
# if angka > 0:
#     print(f"Angka positif")

# else:
#     print(f"Angka negatif") # ini terlalu panjang dan ribet

hasil = "Positif" if angka > 0 else "Negatif" # kalau pakai ternary operator, lebih ringkas 
print(f"Angka {hasil}")