import time, datetime

data_absen = []

hari_list = ["Senin", "Selasa", "Rabu", "Kamis", "Jum'at", "Sabtu", "Minggu"]
now = datetime.datetime.now()
hari = hari_list[now.weekday()]
tanggal = (datetime.date.today().strftime("%d-%m-%Y"))

def absen():
    print("==Selamat Presensi==")
    nama = input("Masukan Nama Anda : ")
    nim = input("Masukan NIM anda : ")

    waktu = time.localtime()
    jam = waktu.tm_hour
    menit = waktu.tm_min
    detik = waktu.tm_sec
    waktu_kedatangan = f"{jam}:{menit}:{detik:02d}"

    data = f"{nama} dengan NIM {nim} absen pada hari {hari} tanggal {tanggal} dan pada jam {waktu_kedatangan}"
    
    data_absen.append(data)

    with open("absen.txt", "a") as file:
        file.write(data + "\n")

    print("===Data Tersimpan===")


def data():
    print("===Data Presensi===")

    try:
        with open("absen.txt", "r") as file:
            lines = file.readlines()

        if not lines:
            print("===Belum Ada Mahasiswa yang Presensi===")
            return

        for i, d in enumerate(lines, start=1):
            print(f"{i}. {d.strip()}")

    except FileNotFoundError:
        print("===File Absen Tidak tersedia===")