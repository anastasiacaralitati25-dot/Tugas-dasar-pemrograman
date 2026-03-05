orang = int(input("Masukkan jumlah orang dalam rumah: "))

air_per_orang = 2.5
hari = 7
galon = 19
harga = 19000

total_air = orang * air_per_orang * hari

jumlah_galon = -(-total_air // galon)

biaya = jumlah_galon * harga

print("Total kebutuhan air per minggu:", total_air, "liter")
print("Jumlah galon yang dibeli:", jumlah_galon)
print("Total biaya:", biaya)