# 2 Parsing Data
# a. Diberikan buffer berikut: 15 Point
# [0x42, 0x48, 0x00, 0x00]
# Tugas: Konversikan buffer tersebut menjadi bilangan float32 Big Endian. Tampilkan hasil konversi ke konsol.

import struct 

buffer = [0x42, 0x48, 0x00, 0x00]

value = struct.unpack('>f', bytes(buffer))[0]
print(value)