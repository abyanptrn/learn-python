# continue itu sama seperti "nge skip"

# skip angka genap
for i in range(1, 10):
    if i % 2 == 0: # jika angka habis dibagi 2
        continue # lewati angka genap
    print(i) # hanya mencetak angka ganjil