# NAMA : Dafhan Alfarouqh Erycs
# NIM  : 22615049
# KELAS: B
# NOTA PEMBELIAN PAKET PRAKTIKUM
data_uji = [
    ("A", ("Paket Kabel", 25000), 5),
    ("B", ("Paket Kabel", 25000), 6),
    ("C", ("Paket Sensor", 37500.50), 4)
]
for uji, produk, jumlah in data_uji:
    nama, harga = produk
    subtotal = harga * jumlah

    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0

    bayar = subtotal - diskon
    print("=====================================")
    print("   NOTA PEMBELIAN PAKET PRAKTIKUM")
    print("=====================================")  
    print("uji         :", uji)
    print("Nama Paket  :", nama)
    print("Jumlah      :", jumlah)
    print("Harga       : Rp{:,.2f}".format(harga))
    print("Subtotal    : Rp{:,.2f}".format(subtotal))
    print("Diskon      : Rp{:,.2f}".format(diskon))
    print("Total Bayar : Rp{:,.2f}".format(bayar))
