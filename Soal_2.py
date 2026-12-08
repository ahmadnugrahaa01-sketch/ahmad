# NIM: [22615051]
# Nama: [Ahmad Yani Nugaraha]


def cetak_nota(produk: tuple[str, float], jumlah: int) -> None:
  nama_paket, harga = produk
  subtotal = harga * jumlah

  if subtotal >= 150000:
    diskon = 0.10 * subtotal
  else:
    diskon = 0.0

  bayar = subtotal - diskon

  print("-" * 46)
  print(f"{'Paket':<16}: {nama_paket:<27}")
  print(f"{'Jumlah':<16}: {jumlah:>27}")
  print(f"{'Harga Satuan':<16}: {harga:>27.2f}")
  print(f"{'Subtotal':<16}: {subtotal:>27.2f}")
  print(f"{'Diskon (10%)':<16}: {diskon:>27.2f}")
  print(f"{'Total Bayar':<16}: {bayar:>27.2f}")
  print("-" * 46)


if __name__ == "__main__":
  print("=== Data Uji A ===")
  cetak_nota(("Paket Kabel", 25000), 5)

  print("\n=== Data Uji B ===")
  cetak_nota(("Paket Kabel", 25000), 6)

  print("\n=== Data Uji C ===")
  cetak_nota(("Paket Sensor", 37500.50), 4)