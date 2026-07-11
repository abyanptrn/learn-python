# operator aritmatika
print(" === OPERATOR ARITMATIKA ===")

a = 10
b = 3

print(f"a + b = {a + b}") # tambah +
print(f"a - b = {a - b}") # kurang -
print(f"a * b = {a * b}") # kali *
print(f"a / b = {a / b}") # bagi /

print(f"a // b = {a // b}") # pembagian bulat //
print(f"a % b = {a % b}") # modulo (sisa pembagian)
print(f"a ** b = {a ** b}") # pangkat

# contoh compound assignment
print("\n === COMPOUND ASSIGNMENT ===")

x = 5
print(f"x awal adalah {x}")

x += 5 # sebenarnya sama aja dengan x = x + 5
print(f"x += 5 adalah {x}") # hasilnya 10, karena x awal tambah 5

x -= 7 # sama aja dengan x = x - 7
print(f"x -= 7 adalah {x}") # hasilnya 3, karena dia pakai x yang baru 

x *= 10 
print(f"x *= 10 adalah {x}")

x /= 5
print(f"x /= 5 adalah {x}")

# INGAT!, program dibaca dari atas ke bawah, 
# jadi x di paling pertama bisa ditimpa dengan x yang ada di bawah

# operator perbandingan
print("\n === OPERATOR PERBANDINGAN ===")

a = 10
b = 5

print(f"a > b adalah {a > b} ")
print(f"a < b adalah {a < b} ")
print(f"a >= b adalah {a >= b} ")
print(f"a <= b adalah {a <= b} ")
print(f"a == b adalah {a == b} ")
print(f"a != b adalah {a != b} ")

nama1 = "Abyan"
nama2 = "abyan"
nama3 = "Abyan"

print(f"nama1 = {nama1}")
print(f"nama2 = {nama2}")
print(f"nama3 = {nama3}")

print(f"apakah nama 1== nama2?, {nama1 == nama2}") # case sensitive
print(f"apakah nama 1== nama3?, {nama1 == nama3}")

# operator logika
print("\n === OPERATOR LOGIKA ===")

umur = 25
print(umur > 18 and umur < 30) # and, True karena keduanya True

hari = "Sabtu"
print(hari == "Sabtu" or hari == "Minggu") # or, True karena salah satunya True

aktif = True
print(not aktif) # nilai nya dibalik jadi False

# operator string
print("\n === OPERATOR STRING ===")

nama_depan = "Abyan"
nama_tengah = "Putra"
nama_belakang = "Aan"

print(nama_depan + " " + nama_tengah + " " + nama_belakang) # concatenation

garis = "-"
print(garis * 20) # repetition, garis nya diulang 20x

kalimat = "abyan suka ngoding python"
print("abyan" in kalimat)
print("java" in kalimat)