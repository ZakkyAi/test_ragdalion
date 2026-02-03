# 1 Data Communication 40 Point
# Sebuah perangkat energi mengirimkan data melalui protokol Modbus TCP. Berikut struktur register yang dibaca:
# - Register 30001–30002: Energi (kWh) dalam format float32 (2 register)
# - Register 30003: Status alat (1 = aktif, 0 = mati)

# Tugas:
# - Buat program yang membaca data dari perangkat Modbus TCP setiap 5 detik.
# - Konversikan data kWh menjadi format float (jika diperlukan).
# - Kirim data ke MQTT Broker (Disediakan) dan topik "Ragdalion/test/nama"
# Nilai bonus (maks 5 poin):
# Buat tampilan sederhana untuk menampilkan data kWh dan status secara realtime.

import time
import streamlit as st 
import pymodbus as pymodbus
import time 
import paho.mqtt.client as mqtt

mod_ip = "192.168.1.100"
broker_mqtt = "Ragdalion/test/nama"
topic = "Ragdalion/test/nama"

client_modbus = pymodbus.client.sync.TCPClient(mod_ip, 502)
client_modbus.connect()

client_mqtt = mqtt.Client()
client_mqtt.connect(broker_mqtt)

while True:
    client_modbus.read_holding_registers(address=0, count=1)
    client_mqtt.publish(topic, client_modbus.read_holding_registers(address=0, count=1))
    time.sleep(5)



    
