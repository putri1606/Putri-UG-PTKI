# membuat segiiga dengan kata terbalik
nama = input("Masukkan Kata: ")
for i in range(len(nama), 0, -1): # setelah len(nama) gak bisa dikasih koma karena step = 4
    print(nama[0:i])