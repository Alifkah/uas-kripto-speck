"""Implementasi Speck 64/128 (buatan sendiri, tanpa library kriptografi).

Parameter Speck 64/128:
- Ukuran blok : 64 bit = 2 word x 32 bit
- Ukuran kunci: 128 bit = 4 word x 32 bit
- Jumlah ronde: 27
- Rotasi      : ROR 8 (alpha) dan ROL 3 (beta)
"""

WORD_BITS = 32
MASK = (1 << WORD_BITS) - 1  # 0xFFFFFFFF, untuk membatasi hasil ke 32 bit
ALPHA = 8                    # rotasi kanan
BETA = 3                     # rotasi kiri
ROUNDS = 27


# --- [ROR] Rotasi bit ke kanan (Right Rotation) ---
def ror(x, r):
    """Right rotation (circular shift ke kanan) pada word 32 bit."""
    return ((x >> r) | (x << (WORD_BITS - r))) & MASK


# --- [ROL] Rotasi bit ke kiri (Left Rotation) ---
def rol(x, r):
    """Left rotation (circular shift ke kiri) pada word 32 bit."""
    return ((x << r) | (x >> (WORD_BITS - r))) & MASK


# --- [KEY SCHEDULE] Pembangkitan 27 round key dari master key ---
def expand_key(key_words):
    """Key schedule: dari 4 word master key menjadi 27 round key.

    key_words = (k0, l0, l1, l2) -- word paling kanan adalah k0.
    """
    if len(key_words) != 4:
        raise ValueError("Master key harus terdiri dari 4 word")

    k = [key_words[0]]
    l = list(key_words[1:])

    for i in range(ROUNDS - 1):
        l.append(((k[i] + ror(l[i], ALPHA)) & MASK) ^ i)  # l_{i+3}
        k.append(rol(k[i], BETA) ^ l[-1])                 # k_{i+1}

    return k


# --- [ENKRIPSI] Enkripsi satu blok 64 bit (x, y) ---
def encrypt_block(x, y, round_keys):
    """Enkripsi satu blok 64 bit (x, y) dengan 27 round key."""
    for rk in round_keys:
        x = ((ror(x, ALPHA) + y) & MASK) ^ rk
        y = rol(y, BETA) ^ x
    return x, y


# --- [DEKRIPSI] Dekripsi satu blok 64 bit (x, y) ---
def decrypt_block(x, y, round_keys):
    """Dekripsi satu blok 64 bit; round key dipakai terbalik."""
    for rk in reversed(round_keys):
        y = ror(y ^ x, BETA)
        x = rol(((x ^ rk) - y) & MASK, ALPHA)
    return x, y
