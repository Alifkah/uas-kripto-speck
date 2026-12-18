# Implementasi Speck 64/128 (Python)

Implementasi algoritma *lightweight block cipher* **Speck 64/128** menggunakan Python murni tanpa library kriptografi eksternal, untuk keperluan UAS Mata Kuliah Kriptografi (INF5513).

## Parameter Speck 64/128
- **Ukuran blok**: 64 bit (2 word × 32 bit)
- **Ukuran kunci**: 128 bit (4 word × 32 bit)
- **Jumlah ronde**: 27 ronde
- **Rotasi**: ROR 8 ($\alpha = 8$) dan ROL 3 ($\beta = 3$)

## Struktur Folder
```text
speck-64-128/
├── speck.py       # Implementasi inti Speck 64/128 (ARX, key schedule, enkripsi, dekripsi)
├── main.py        # Program utama interaktif untuk input hex dari pengguna
├── test_speck.py  # Pengujian otomatis (test vector resmi & 500x round-trip acak)
└── README.md      # Dokumentasi proyek, cara menjalankan, referensi, dan catatan AI
```

## Cara Menjalankan

Pastikan Python 3.8+ sudah terpasang.

### 1. Menjalankan Pengujian Otomatis
```bash
python test_speck.py
```

### 2. Menjalankan Program Utama (Demo)
```bash
python main.py
```

Contoh input menggunakan *test vector* resmi:
- **Kunci (128 bit / 32 hex)**: `1b1a1918131211100b0a090803020100`
- **Plaintext (64 bit / 16 hex)**: `3b7265747475432d`
- **Ciphertext yang diharapkan**: `8c6fa548454e028b`

## Referensi Primer
1. Beaulieu, R., Shors, D., Smith, J., Treatman-Clark, S., Weeks, B., & Wingers, L. (2013). *The SIMON and SPECK Families of Lightweight Block Ciphers*. IACR Cryptology ePrint Archive, Paper 2013/404. https://eprint.iacr.org/2013/404
2. Beaulieu, R., Shors, D., Smith, J., Treatman-Clark, S., Weeks, B., & Wingers, L. (2015). *SIMON and SPECK: Block Ciphers for the Internet of Things*. IACR Cryptology ePrint Archive, Paper 2015/585. https://eprint.iacr.org/2015/585
3. Dinur, I. (2014). *Improved Differential Cryptanalysis of Round-Reduced Speck*. SAC 2014, LNCS 8781, hlm. 147–164. Springer.

## Catatan Penggunaan AI
Kode program ini disusun berdasarkan Modul Belajar Speck 64/128 dengan bantuan alat bantu AI. Sesuai ketentuan UAS, sumber referensi dan penggunaan alat bantu AI wajib dicantumkan di README dan slide presentasi.
