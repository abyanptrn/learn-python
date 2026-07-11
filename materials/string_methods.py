contoh = "AbYan MakaN NASi"

print(contoh.upper()) # semuanya jadi huruf besar
print(contoh.lower()) # semuanya jadi huruf kecil
print(contoh.title()) # setiap awal kata jadi kapital
print(contoh.capitalize()) # cuma di awal string jadi kapital

contoh2 = "   i love java java  "

print(contoh2.strip()) # whitespace nya jadi hilang
print(contoh2.replace("java", "python")) # "java" berubah jadi "python"
print(contoh2.count("java")) # kata "java" muncul 2x
print(contoh2.find("a")) # karakter "a" pertama kali muncul di index ke 11
