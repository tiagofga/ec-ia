import unittest
from kmeans_manual import ajustar


class TestKMeans(unittest.TestCase):
    def test_exemplo(self):
        c, g, h = ajustar([(0,), (2,), (8,), (10,)], 2,
                          centros=[(0,), (8,)])
        self.assertEqual(c, [(1,), (9,)])
        self.assertEqual(g, [0, 0, 1, 1])
        self.assertEqual(h[-1], 4)

    def test_monotonia(self):
        _, _, h = ajustar([(0,), (2,), (3,), (8,), (10,), (11,)], 2,
                          centros=[(0,), (3,)])
        self.assertTrue(all(a >= b-1e-10 for a, b in zip(h, h[1:])))

    def test_seed(self):
        x = [(0,), (2,), (8,), (10,)]
        self.assertEqual(ajustar(x, 2), ajustar(x, 2))

    def test_invalido(self):
        with self.assertRaises(ValueError):
            ajustar([(0,)], 2)


if __name__ == "__main__":
    unittest.main()
