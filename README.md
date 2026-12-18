# KasirPintar AI

Prototipe platform kasir untuk UMKM dengan mode offline dan prediksi stok.
Tugas UAS Manajemen Proyek Perangkat Lunak, Kelompok 5, Kelas C, S1 Informatika, UPN Veteran Jakarta.

Anggota:
- Dimas Reza Nugraha (2510511067)
- Muhammad Akbar Alfarizy (2510511068)
- Andaru Rasyid Shiddiq (2510511069)
- Byan Azriel Pradipta (2510511070)
- Samuel Christian Alexander (2510511073)

## Isi repositori
- `kasir_core.py`: logika inti (hitung total, kurangi stok, login, sinkronisasi offline idempoten, titik pesan ulang).
- `test_kasir_core.py`: unit test untuk modul inti.
- `demo/index.html`: demo web kasir, stok, dashboard pemilik, prediksi 7 hari, dan asisten laporan.
- `screenshots/`: tangkapan layar demo.
- `docs/log_pytest.txt`: log hasil pytest.

## Menjalankan
Demo: buka `demo/index.html` di browser. Akun contoh `kasir@toko.id` atau `pemilik@toko.id`, kata sandi `rahasia123`.

Unit test:

    pip install pytest
    pytest -v

## Catatan
Ini prototipe web yang memodelkan rancangan di laporan, bukan aplikasi Flutter dan NestJS penuh. Data penjualan adalah data contoh (sintetis). Asisten laporan memakai aturan kata kunci, belum LLM. QRIS belum diimplementasikan.
