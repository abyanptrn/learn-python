nama = "Abyan"
umur = 16
kota = "Banda Aceh"

perkenalan = f"Halo!, nama saya {nama},\nsaya berumur {umur}, dan saya tinggal di kota {kota}"
print(perkenalan)

# di dalam f-string, kita juga bisa mengeksekusi sesuatu lgsung di dalamnya
harga_barang = 20000
jumlah = 3

total = f"Total: Rp {harga_barang * jumlah:,}"
print(total)

# bisa juga pakai string methods
nama_user = "abyan putra aan"
halo = f"Halo {nama_user.title()}"

print(halo)