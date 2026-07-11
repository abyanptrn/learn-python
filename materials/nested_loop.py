# perulangan di dalam perulangan

print("Tabel perkalian")

for i in range(1, 6): # angka sebelum tanda "x"
    for j in range(1, 6): # angka setelah tanda "x"
        hasil = i * j
        print(i, "x", j, "=", hasil)
    print("=========")
