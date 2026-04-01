totalhari = int(input("masukkan total hari      :"))

#proses
tahun =  totalhari // 360
sisatahun = totalhari % 360

bulan = sisatahun // 30
sisabulan = sisatahun % 30

hari = sisabulan % 360

print("hasil konversi  :", totalhari, "hari adalah  :", tahun, "tahun", bulan, "bulan", hari, "hari")