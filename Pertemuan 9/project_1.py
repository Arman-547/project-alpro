import datetime, pilihan as p

hari_list = ["Senin", "Selasa", "Rabu", "Kamis", "Jum'at", "Sabtu", "Minggu"]
now = datetime.datetime.now()
hari = hari_list[now.weekday()]
tanggal = (datetime.date.today().strftime("%d-%m-%Y"))

print("===Presensi", hari, tanggal,"===")
print("1. Presensi")
print("2. Data")
print("3. Keluar")

nomor = input("Masukan pilihan anda : ")

while nomor != "3":
    if nomor == "1":
        p.absen()
    elif nomor == "2":
        p.data()
    else:
        print("===Perintah tidak diketahui===")

    nomor = input("Masukan pilihan anda : ")

print("===Terima Kasih!===")