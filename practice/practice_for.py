## SOAL NO. 1
daftar_belanja = ["Beras", "Telur", "Minyak", "Gula", "Kopi"]
for item in daftar_belanja:
    print(item)

## SOAL NO. 2
total = 0 # variable penampung, biar hasilnya 1 total

harga = [12000, 5000, 18000, 7000]
for tambah in harga:
    print(tambah)
    total += tambah

print(f"Total belanja adalah : {total}")

## SOAL NO. 3

# tes tes aja, just for learn 
# password = input("Masukkan Password : ")

# while password != "python123":
#     print("Password salah")
#     if password == "python123":
#         print("Berhasil")

password = ""

while password != "python123":
    password = input("Masukkan Password : ")
    if password != "python123":
        print("Password Salah")

print("Login berhasil")

## SOAL NO. 4
nilai = [78, 65, 90, 55, 88]
jumlah_lulus = 0 # variable penampung

for item in nilai:

    if item >= 75:
        jumlah_lulus += 1

print(jumlah_lulus)

## SOAL NO. 5
saldo = 500000 # saldo awal

while saldo >= 0:
   tarik_uang = int(input("Masukkan jumlah penarikan : "))
   saldo -= tarik_uang

   if saldo <= 0:
       print("Saldo tidak cukup")

print(f"Saldo anda sisa {saldo}") # logikanya kurang bagus, nanti perbaiki

## SOAL NO. 6

produk = ["Laptop", "Mouse", "Keyboard", "Monitor", "Flashdisk"]
cari_produk = str(input("Masukkan produk yang dicari : "))

ditemukan = False # menentukan produk ketemu atau ga

for item in produk:
   if item == cari_produk:
       ditemukan = True
       print("Produk ditemukan")

if ditemukan == False:
   print("Produk tidak ditemukan")

## SOAL NO. 7 

pengeluaran = [10000, 25000, 8000, 12000, 15000]

total = 0
rata_rata = 0

for item in pengeluaran:
    total += item
    rata_rata = total / len(pengeluaran)

print(f"total adalah : {total}")
print(f"rata-rata adalah : {rata_rata}")
