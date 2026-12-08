# NIM: 22615051
# Nama: Ahmad Yani Nugraha

NAMA_FILE = "peserta_praktikum.txt"


def proses_arsip(peserta_awal: list[str], peserta_baru: str) -> None:
  teks_awal = "\n".join(peserta_awal) + "\n"

  with open(NAMA_FILE, "w", encoding="utf-8") as file_tulis:
    file_tulis.write(teks_awal)

  with open(NAMA_FILE, "a", encoding="utf-8") as file_tambah:
    file_tambah.write(peserta_baru + "\n")

  with open(NAMA_FILE, "r", encoding="utf-8") as file_baca:
    isi_file = file_baca.read()

  print(isi_file, end="")


if __name__ == "__main__":
  print("=== Data Uji A ===")
  proses_arsip(["Ayu", "Budi", "Citra"], "Dinda")

  print("=== Data Uji B ===")
  proses_arsip(["Eko", "Fani", "Gilang"], "Hana")