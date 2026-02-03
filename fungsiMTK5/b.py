# b. Sebuah sensor jarak memberikan nilai pembacaan (dalam satuan mm) yang tidak selalu akurat. 15 point
# setelah melakukan pengujian dan mendapatkan data sebagai berikut:
# Nilai Sensor (x) Nilai Aktual (y)
# 1000 1053
# 2000 2010
# 3000 2960
# 4000 3910
# Tugas:
# Gunakan metode regresi linear untuk mencari persamaan yang dapat mengubah nilai sensor (x) menjadi nilai aktual (y).
# Gunakan bahasa pemrograman yang kamu kuasai untuk menghitung persamaan tersebut.

import numpy as np

x = np.array([1000,2000,3000,4000])
y = np.array([1053,2010,2960,3910])


m, b = np.polyfit(x,y,1)
print(f"persamaan: y = {m:.4f}x + {b:.2f}")