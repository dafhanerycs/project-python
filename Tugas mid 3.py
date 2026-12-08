# NAMA : Dafhan Alfarouqh Erycs
# NIM  : 22615049
# KELAS: B
# REKAP NILAI PRAKTIKUM
data_uji = [
    ("A", [("Ayu",80, 90), ("Budi", 75, 85), ("Citra", 90, 88)]),
    ("B", [("Dinda",100, 90), ("Eko", 60, 70), ("Fani", 85, 75)])
]
for uji, data in data_uji:
    total = 0
    print("=====================================")
    print("        REKAP NILAI PRAKTIKUM")
    print("=====================================") 
    print("data uji", uji)
    print("-" * 55)
    print("{:<10} {:>10} {:>10} {:>12}".format(
        "Nama", "Tugas", "Kuis", "Nilai Akhir"
    ))
    for nama, tugas, kuis in data:
        akhir = (0.60 * tugas) + (0.40 * kuis)
        total += akhir
        print("{:<10} {:>10} {:>10} {:>12.2f}".format(
            nama, tugas, kuis, akhir
        ))

    rata = total / len(data)
    print("-" * 55)
    print("Rata-rata Nilai Kelas: {:.2f}".format(rata))
