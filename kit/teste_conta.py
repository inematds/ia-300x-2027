import unittest
from conta import *

class T(unittest.TestCase):
    def test_quatro_finais_do_grafico(self):
        r = [horas(INICIO_H, MESES, d, f) for _, d, f in FINAIS]
        for valor, alvo in zip(r, (MES_H, 5 * MES_H, 9 * ANO_H, 300 * ANO_H)):
            self.assertLess(abs(math.log2(valor / alvo)), 0.35, humano(valor))   # menos de 1/3 de dobra
    def test_uma_dobra(self): self.assertAlmostEqual(horas(10, 3, 3), 20)
    def test_acelerar_rende_mais(self): self.assertGreater(dobras(12, 1.7, .7), dobras(12, 1.7))
    def test_erro_acumulado(self): self.assertAlmostEqual(termina_tudo(95, 50), 7.69, 1)
    def test_entrada_ruim(self):
        for a in ((0, 1), (1, 0), (1, -2)):
            with self.assertRaises(ValueError): dobras(*a)
        with self.assertRaises(ValueError): termina_tudo(101, 5)

if __name__ == "__main__": unittest.main()
