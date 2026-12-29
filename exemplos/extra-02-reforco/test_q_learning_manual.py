import unittest
from copy import deepcopy
from q_learning_manual import passo, atualizar, treinar, avaliar


class TestQLearning(unittest.TestCase):
    def test_bloqueio(self):
        self.assertEqual(passo((1, 0), 1), ((1, 0), -1.0, False))

    def test_terminal(self):
        self.assertEqual(passo((3, 2), 1), ((3, 3), 10.0, True))
        q = {(3, 2): [2.0]*4, (3, 3): [99.0]*4}
        atualizar(q, (3, 2), 1, 10, (3, 3), True, .3, .9)
        self.assertAlmostEqual(q[(3, 2)][1], 4.4)

    def test_atualizacao(self):
        q = {(0, 0): [2.0]*4, (0, 1): [5.0]*4}
        atualizar(q, (0, 0), 1, -1, (0, 1), False, .3, .9)
        self.assertAlmostEqual(q[(0, 0)][1], 2.45)

    def test_reprodutibilidade_e_avaliacao(self):
        q = treinar(100)
        self.assertEqual(q, treinar(100))
        antes = deepcopy(q)
        avaliar(q, n=10)
        self.assertEqual(q, antes)


if __name__ == "__main__":
    unittest.main()
