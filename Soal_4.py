# NIM: 22615051
# Nama: Ahmad Yani Nugraha


def kelola_antrean(
    antrean: list[str], nama_baru: str, nama_prioritas: str
) -> None:
  antrean.append(nama_baru)
  antrean.insert(0, nama_prioritas)
  dilayani = antrean.pop(0)

  print(f"Dilayani          : {dilayani}")
  print(f"Sisa antrean      : {antrean}")
  print(f"Jumlah tersisa    : {len(antrean)}")
  print(f"Dua nama terdepan : {antrean[:2]}")


if __name__ == "__main__":
  print("=== Data Uji A ===")
  kelola_antrean(["Andi", "Budi", "Citra"], "Dinda", "Eko")

  print("\n=== Data Uji B ===")
  kelola_antrean(["Fani", "Gilang", "Hana"], "Indra", "Joko")