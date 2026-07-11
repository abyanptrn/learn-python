# 🧠 Soal 1 — Profil User (input + type conversion + interpolation)

# Buat program yang:

# meminta nama (string)
# meminta umur (string → ubah ke int)
# meminta tinggi badan dalam cm (string → float)

# Lalu tampilkan output seperti ini:

# Halo, nama saya [nama], saya berumur [umur] tahun.
# Tinggi saya adalah [tinggi] cm.
# Tahun depan umur saya [umur+1].

nama = input("Masukkan Nama Anda :")
umur = input("Masukkan Umur Anda :")
tinggi_badan = input("Masukkan Tinggi Badan Anda :")

print(f"Halo, nama saya {nama}, saya berumur {umur} tahun,\ntinggi saya adalah {float(tinggi_badan)} cm, tahun depan saya berumur {int(umur) + 1}")

# 🧠 Soal 2 — Analyzer Kata (string methods + indexing + slicing)

# User memasukkan sebuah kata atau kalimat.

# Program harus:

# Tampilkan huruf pertama dan terakhir
# Tampilkan 3 huruf pertama
# Tampilkan 3 huruf terakhir
# Tampilkan versi:
# uppercase
# lowercase
# title case

kalimat = input("Masukkan sebuah kalimat: ")

print(f"Huruf Pertama:{kalimat[0]}")
print(f"Huruf Terakhir:{kalimat[-1]}")

print(f"3 Huruf Pertama:{kalimat[0:3]}")
print(f"3 Huruf Terakhir:{kalimat[-4:-1]}")

print(f"UPPER: {kalimat.upper()}")
print(f"lower: {kalimat.lower()}")
print(f"Title: {kalimat.title()}")

# 🧠 Soal 3 — Format Kode Rahasia (escape characters + slicing + indexing)

# User memasukkan string kode:

# Contoh:

# AB12CD34EF

# Program harus:

# ambil 2 karakter pertama → grup A
# ambil 2 karakter setelah itu → grup B
# ambil 2 karakter terakhir → grup C

# Output format:

# Group A: AB
# Group B: 12
# Group C: EF
# Format: AB\n12\nEF

kode = input("Masukkan kode: ")

group_a = kode[:2]
group_b = kode[2:4]
group_c = kode[-2:]

print(f"Group A: {group_a} \nGroup B: {group_b} \nGroup C: {group_c}")
print(f"Format \n{group_a} \n{group_b} \n{group_c}")

# 🧠 Soal 4 — Kalkulator Mini (input + konversi tipe + multiple assignment)

# User input dalam 1 baris:

# 10 5

# Artinya dua angka.

# Program harus:

# memisahkan input menjadi 2 angka (multiple assignment)
# ubah ke int
# hitung:
# jumlah
# selisih
# perkalian
# pembagian

# Output:

# A = 10, B = 5
# A + B = 15
# A - B = 5
# A * B = 50
# A / B = 2.0

a_str, b_str = input("Masukkan 2 angka yang akan dioperasikan: ").split()

# konversi ke int

a_int = int(a_str)
b_int = int(b_str)

print(f"A = {a_int}, B = {b_int}")
print(f"A + B = {a_int + b_int}")
print(f"A - B = {a_int - b_int}")
print(f"A * B = {a_int * b_int}")
print(f"A / B = {a_int / b_int}")