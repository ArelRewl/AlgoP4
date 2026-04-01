#input
totaldetik = int(input("masukkan total detik     :"))

#proses
hari = totaldetik // 86400
sisahari = totaldetik % 86400

jam = sisahari // 3600
sisajam = sisahari % 3600

menit = sisajam //60
detik = sisajam % 60

#output
print("hasil konversi ", totaldetik, "detik adalah,", hari, "hari,", jam, "jam,", menit, "menit,", detik, "detik,")