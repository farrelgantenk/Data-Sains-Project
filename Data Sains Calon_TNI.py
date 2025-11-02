import pandas as pd
import numpy as np

#  Baca data
data = pd.read_csv("calon_tni.csv")

print("=== Data Calon TNI ===")
print(data.head())

# Melihat informasi struktur dataset
print("\n=== Info Dataset ===")
print(data.info())

# Statistik dasar
print("\n=== Statistik Tinggi Badan ===")
print(data['tinggi'].describe())

# Mengecek data kosong
print("\n=== Cek Missing Values ===")
print(data.isnull().sum())

# Mengecek data duplikat
print("\n=== Cek Data Duplikat ===")
print(data.duplicated().sum())

# pengecekan jika ada nilai kosong di kolom tinggi
if data['tinggi'].isnull().sum() > 0:
    rata2 = data['tinggi'].mean()
    data['tinggi'].fillna(rata2, inplace=True)
    print("\nNilai kosong pada kolom tinggi telah diganti dengan rata-rata:", rata2)
else:
    print("\nTidak ada data kosong yang perlu diimputasi.")

print("\n=== Data Setelah Imputasi ===")
print(data)

# rata-rata tiggi
rata2_tinggi = data['tinggi'].mean()
tertinggi = data['tinggi'].max()
terendah = data['tinggi'].min()
median = data['tinggi'].median()

print("\nRata-rata tinggi : {:.2f} cm".format(rata2_tinggi))
print("Tertinggi         : {} cm".format(tertinggi))
print("Terendah          : {} cm".format(terendah))
print("Median            : {:.1f} cm".format(median))


#  Hitung rata-rata untuk pembanding
rata2 = data["tinggi"].mean()

print("\n=== Calon di atas rata-rata tinggi ===")
print(data[data["tinggi"] > rata2][["nama", "alamat", "tinggi"]])

print("\n=== Urutan dari Tertinggi ke Terendah ===")
urut = data.sort_values(by="tinggi", ascending=False)
print(urut[["nama", "alamat", "tinggi"]])

#  Tambah kategori tinggi
def kategori_tinggi(x):
    if x < 170:
        return "Pendek"
    elif 170 <= x < 180:
        return "Sedang"
    else:
        return "Tinggi"

data["kategori"] = data["tinggi"].apply(kategori_tinggi)

print("\n=== Data dengan Kategori ===")
print(data)

#  umlah per kategori
print("\n=== Jumlah Calon per Kategori ===")
print(data["kategori"].value_counts())

# Statistik lanjutan 
std_dev = data["tinggi"].std()
varian = data["tinggi"].var()

print("\n=== Statistik Lanjutan ===")
print(f"Standar Deviasi : {std_dev:.2f}")
print(f"Variansi        : {varian:.2f}")

# Calon dengan tinggi tertinggi
tertinggi = data.loc[data["tinggi"].idxmax()]
print("\n=== Calon dengan Tinggi Badan Tertinggi ===")
print(f"Nama   : {tertinggi['nama']}")
print(f"Alamat : {tertinggi['alamat']}")
print(f"Tinggi : {tertinggi['tinggi']} cm")
