"""Program utama: input plaintext dan kunci dalam heksadesimal, lalu enkripsi/dekripsi."""

from speck import expand_key, encrypt_block, decrypt_block


# --- [INPUT HEX] Validasi dan konversi input heksadesimal ---
def baca_hex(pesan, jumlah_digit):
    """Membaca string heksadesimal dan memastikan panjangnya sesuai."""
    while True:
        s = input(pesan).strip().lower().replace(" ", "")
        if len(s) != jumlah_digit:
            print(f"  Harus {jumlah_digit} digit heksadesimal, Anda memasukkan {len(s)}.")
            continue
        try:
            return int(s, 16)
        except ValueError:
            print("  Input mengandung karakter yang bukan heksadesimal.")


# --- [MAIN] Alur utama program enkripsi & dekripsi ---
def main():
    print("=== Speck 64/128 ===")
    print("Masukkan kunci 128 bit (32 digit hex), plaintext 64 bit (16 digit hex).")
    key_hex = baca_hex("Kunci : ", 32)
    pt_hex = baca_hex("Plain : ", 16)

    # Pecah kunci 128 bit menjadi 4 word 32 bit (word paling kanan = k0)
    key = tuple((key_hex >> (32 * i)) & 0xFFFFFFFF for i in range(4))
    # Pecah plaintext 64 bit menjadi X (kiri) dan Y (kanan)
    x, y = (pt_hex >> 32) & 0xFFFFFFFF, pt_hex & 0xFFFFFFFF

    rk = expand_key(key)
    cx, cy = encrypt_block(x, y, rk)
    print(f"Cipher  : {cx:08x}{cy:08x}")

    dx, dy = decrypt_block(cx, cy, rk)
    print(f"Dekripsi: {dx:08x}{dy:08x}")
    print("OK, dekripsi kembali ke plaintext." if (dx, dy) == (x, y) else "GAGAL")


if __name__ == "__main__":
    main()
