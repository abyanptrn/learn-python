# for loop dengan string
nama = "Abyan"
for huruf in nama:
    print(huruf)

kata = input("Masukkan kata:")
print(f"Ini adalah huruf-huruf di dalam kata {kata}")
for huruf in kata:
    print("-", huruf)

# tampilkan "DONE!" saat loop udah selesai
for n in range(11):
    print(n)

else:
    print("DONE!")