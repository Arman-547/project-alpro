import time

data_absen = []

def absen2():
    print("==Selamat Absen==")
    nama = input("Masukan Nama Anda : ")
    nim = input("Masukan NIM anda : ")

    waktu = time.localtime()
    jam = waktu.tm_hour
    menit = waktu.tm_min
    detik = waktu.tm_sec
    waktu_kedatangan = f"{jam}:{menit}:{detik:02d}"

    data = f"{nama} dengan NIM {nim} absen pada jam {waktu_kedatangan}"
    
    data_absen.append(data)

    with open("absen.txt", "a") as file:
        file.write(data + "\n")

    print("===Data Tersimpan===")


def data2():
    print("===Data Absen===")

    try:
        with open("absen.txt", "r") as file:
            lines = file.readlines()

        if not lines:
            print("Belum ada data absen.")
            return

        for i, d in enumerate(lines, start=1):
            print(f"{i}. {d.strip()}")

    except FileNotFoundError:
        print("File absen.txt belum ada.")