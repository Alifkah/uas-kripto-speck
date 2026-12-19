import random
import unittest
from speck import expand_key, encrypt_block, decrypt_block, ROUNDS, MASK


class TestSpeck64128(unittest.TestCase):
    # Test vector resmi (Beaulieu et al., 2013, ePrint 2013/404)
    KEY = (0x03020100, 0x0B0A0908, 0x13121110, 0x1B1A1918)
    PT = (0x3B726574, 0x7475432D)
    CT = (0x8C6FA548, 0x454E028B)

    # --- [TEST] Cek jumlah round key hasil expand_key ---
    def test_jumlah_round_key(self):
        self.assertEqual(len(expand_key(self.KEY)), ROUNDS)

    # --- [TEST] Cek enkripsi dengan test vector resmi ---
    def test_enkripsi_test_vector(self):
        rk = expand_key(self.KEY)
        self.assertEqual(encrypt_block(*self.PT, rk), self.CT)

    # --- [TEST] Cek dekripsi dengan test vector resmi ---
    def test_dekripsi_test_vector(self):
        rk = expand_key(self.KEY)
        self.assertEqual(decrypt_block(*self.CT, rk), self.PT)

    # --- [TEST] Cek enkripsi-dekripsi (round-trip) dengan data acak ---
    def test_round_trip_acak(self):
        rng = random.Random(2026)
        for _ in range(500):
            key = tuple(rng.getrandbits(32) for _ in range(4))
            pt = (rng.getrandbits(32), rng.getrandbits(32))
            rk = expand_key(key)
            ct = encrypt_block(*pt, rk)
            self.assertEqual(decrypt_block(*ct, rk), pt)
            self.assertTrue(all(0 <= v <= MASK for v in ct))

    # --- [TEST] Cek validasi error jika panjang key bukan 4 word ---
    def test_key_salah_panjang(self):
        with self.assertRaises(ValueError):
            expand_key((1, 2, 3))


if __name__ == "__main__":
    unittest.main()
