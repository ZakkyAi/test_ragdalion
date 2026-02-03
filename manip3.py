# Logika dan Manipulasi Data 15 point
# Diberikan sebuah array awal:
# [a, b, c, d]
# Tugas:
# 1. Buat program untuk menggeser array ke kiri sebanyak n kali (misal: n = 3).
# 2. Tampilkan hasil array setelah setiap rotasi.

arr_save = ['a', 'b', 'c', 'd']
n = 5

for j in range (n):
    arr_save = arr_save[1:] + arr_save[:1]
    print(f'rotasi ke- {j+1}:', arr_save)