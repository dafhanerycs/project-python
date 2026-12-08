# NAMA : Dafhan Alfarouqh Erycs
# NIM  : 22615049
# KELAS: B
# KARTU PESERTA PRAKTIKUM
data_uji = [
    ("A", " ayu putri ", "024005", " sti-a "),
    ("B", " BUDI santoso ", "024012", " sti-b ")
]
for uji, nama, nim, kelas in data_uji:
    nama = nama.strip().title()
    kelas = kelas.strip().upper()
    nim = nim.strip()

    kode = kelas + "-" + nim[-3:]
    print("=====================================")
    print("       KARTU PESERTA PRAKTIKUM")
    print("=====================================")
    print("Uji             :", uji)
    print("Nama            :", nama)
    print("NIM             :", nim)
    print("Kelas           :", kelas)
    print("Kode Peserta    :", kode)
