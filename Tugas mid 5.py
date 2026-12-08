# NAMA : Dafhan Alfarouqh Erycs
# NIM  : 22615049
# KELAS: B
# ARSIP PESERTA PRAKTIKUM
data_uji = [
    ("A", ["Ayu", "Budi", "Citra"], "Dinda"),
    ("B", ["Eko", "Fani", "Gilang"], "Hana")
]
for uji, peserta_awal, peserta_baru in data_uji:

    teks_awal = "\n".join(peserta_awal) + "\n"
    with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
        file.write(teks_awal)
    with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
        file.write(peserta_baru + "\n")
    with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
        isi_file = file.read()

    print("=====================================")
    print("ARSIP PESERTA PRAKTIKUM")
    print("=====================================")
    print("Uji:", uji)
    print("Daftar Peserta:")
    print(isi_file)
