# NAMA : Dafhan Alfarouqh Erycs
# NIM  : 22615049
# KELAS: B
# ANTREAN KONSULTASI MAHASISWA
data_uji = [
    ("A", ["Andi", "Budi", "Citra"], "Dinda", "Eko"),
    ("B", ["Fani", "Gilang", "Hana"], "Indra", "Joko")
]
for uji, antrean, nama_baru, nama_prioritas in data_uji:

    antrean.append(nama_baru)
    antrean.insert(0, nama_prioritas)
    dilayani = antrean.pop(0)
    print("=====================================")
    print("ANTREAN KONSULTASI MAHASISWA")
    print("=====================================")   
    print("Uji                :", uji)
    print("Nama Dilayani      :", dilayani)
    print("Sisa Antrean       :", antrean)
    print("Jumlah Orang Sisa  :", len(antrean))
    print("Dua Nama Terdepan  :", antrean[:2])
