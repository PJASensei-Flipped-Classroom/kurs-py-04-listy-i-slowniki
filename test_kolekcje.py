import unittest

from kolekcje import bez_powtorzen, najczestsze, parzyste, policz_slowa


class TestKolekcje(unittest.TestCase):
    def test_parzyste(self):
        self.assertEqual(parzyste([1, 2, 3, 4, 6]), [2, 4, 6])
        self.assertEqual(parzyste([]), [])

    def test_parzyste_nie_zmienia_wejscia(self):
        liczby = [1, 2, 3]
        parzyste(liczby)
        self.assertEqual(liczby, [1, 2, 3])

    def test_bez_powtorzen(self):
        self.assertEqual(bez_powtorzen([3, 1, 3, 2, 1]), [3, 1, 2])
        self.assertEqual(bez_powtorzen(["b", "a", "b"]), ["b", "a"])

    def test_policz_slowa(self):
        self.assertEqual(policz_slowa("Ala ma kota ala"), {"ala": 2, "ma": 1, "kota": 1})

    def test_najczestsze(self):
        self.assertEqual(najczestsze("kot pies kot"), "kot")
        self.assertEqual(najczestsze("pies kot"), "pies")


if __name__ == "__main__":
    unittest.main()
