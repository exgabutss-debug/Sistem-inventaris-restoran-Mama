# Program Inventaris Sistem Sederhana
# Dibuat oleh: Elitta Warda Silitonga (Mahasiswa sistem informasi UT)
def cek_stok():
    stok_bahan = {
        "beras": 20,      # dalam kilogram
        "gula": 10,       # dalam kilogram
        "minyak_goreng": 5, # dalam liter
        "telur": 32,       # dalam butir
        "daging_babi": 80      # dalam kilogram
    }
    print("--- Status Stok Bahan Restoran Mama---")
    for bahan, jumlah in stok_bahan.items():
        # Logika peringatan stok tinggal sedikit
        status = "Cukup"
        if jumlah < 5:
            status = "Stok Habis! Segera Restock!"
        elif jumlah < 10:
            status = "Stok Menipis, Pertimbangkan Restock"
        print(f"{bahan}: {jumlah} kg/liter -> {status}")
# Menjalankan fungsi
if __name__ == "__main__":
    cek_stok()