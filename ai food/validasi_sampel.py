"""
Validasi label turunan (kategori & vegetarian) dengan sampel acak.

LANGKAH 1 - buat sampel:      python validasi_sampel.py
   -> hasil: validasi_sampel.csv (50 menu acak)
LANGKAH 2 - isi manual di Excel, kolom:
      kategori_benar   : isi  y  jika kategori otomatis sudah tepat, n jika salah
      vegetarian_benar : isi  y  jika label vegetarian sudah tepat, n jika salah
      (opsional) kategori_seharusnya : isi jika kamu tulis n
LANGKAH 3 - hitung akurasi:   python validasi_sampel.py hitung
"""
import sys
import pandas as pd

DATA, OUT, N, SEED = "data/makanan.csv", "validasi_sampel.csv", 50, 42

if len(sys.argv) > 1 and sys.argv[1] == "hitung":
    d = pd.read_csv(OUT)
    for kol, nama in [("kategori_benar", "Kategori"), ("vegetarian_benar", "Vegetarian")]:
        v = d[kol].astype(str).str.strip().str.lower()
        v = v[v.isin(["y", "n"])]
        if v.empty:
            print(f"{nama}: belum diisi"); continue
        benar = (v == "y").sum()
        print(f"{nama}: {benar} dari {len(v)} benar ({benar / len(v):.0%})")
    if "kategori_seharusnya" in d:
        salah = d[d["kategori_benar"].astype(str).str.lower().str.strip() == "n"]
        if len(salah):
            print("\nKategori yang salah:")
            print(salah[["nama", "kategori", "kategori_seharusnya"]].to_string(index=False))
else:
    df = pd.read_csv(DATA)
    s = df.sample(N, random_state=SEED)[["nama", "bahan", "kategori", "vegetarian"]].reset_index(drop=True)
    s["kategori_benar"] = ""
    s["vegetarian_benar"] = ""
    s["kategori_seharusnya"] = ""
    s.to_csv(OUT, index=False, encoding="utf-8-sig")      # utf-8-sig agar rapi di Excel
    print(f"{N} menu acak disimpan -> {OUT}")
