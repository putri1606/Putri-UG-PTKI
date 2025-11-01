# Membuat Segitiga dengan Kata

nama = input("Masukkan Kata: ")
for i in range(1, len(nama) +1): # setelah len(nama) gak bisa dikasih koma karena step = 4
    print(nama[0:i])