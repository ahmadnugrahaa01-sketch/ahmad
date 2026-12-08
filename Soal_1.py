# NIM: 22615051
# Nama: Ahmad Yani Nugraha


def buat_kartu(nama: str, nim: str, kelas: str) -> None:
  nama_bersih = nama.strip().title()
  kelas_bersih = kelas.strip().upper()
  kode = kelas_bersih + "_" + nim[-3:]

  print(f"{'Nama Peserta':<15}: {nama_bersih}")
  print(f"{'NIM':<15}: {nim}")
  print(f"{'Kelas':<15}: {kelas_bersih}")
  print(f"{'Kode Peserta':<15}: {kode}")


if __name__ == "__main__":
  print("=== Data Uji A ===")
  buat_kartu("  ayu putri ", "024005", "sti-a")

  print("\n=== Data Uji B ===")
  buat_kartu(" bUDI santoso ", "024012", "sti-b")