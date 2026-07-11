# loop dengan else

kata = input("Masukkan kata : ")
huruf_dicari = input("Masukkan huruf yang dicari : ")

for huruf in kata:
    if huruf == huruf_dicari:
        print(f"huruf {huruf_dicari} ditemukan")
        break

else:
    print(f"huruf {huruf_dicari} tidak ditemukan")