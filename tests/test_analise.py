"""Testes das funcoes do analise.py, usando uma tabela pequena feita a mao."""

import unittest

import pandas as pd

from analise import sem_fatores_de_risco, taxa


def tabela_exemplo():
    return pd.DataFrame(
        {
            "duracao_contrato": ["Monthly", "Annual", "Quarterly", "Annual"],
            "ligacoes_callcenter": [2, 6, 1, 3],
            "dias_atraso": [5, 3, 25, 10],
            "cancelou": [1, 1, 1, 0],
        }
    )


class TestTaxa(unittest.TestCase):
    def test_calcula_a_porcentagem_de_cancelamento(self):
        self.assertAlmostEqual(taxa(tabela_exemplo()), 0.75)

    def test_tabela_sem_cancelamentos(self):
        tabela = pd.DataFrame({"cancelou": [0, 0, 0]})
        self.assertEqual(taxa(tabela), 0)


class TestSemFatoresDeRisco(unittest.TestCase):
    def test_remove_clientes_com_algum_fator_de_risco(self):
        # sobra so o ultimo cliente: anual, 3 ligacoes e 10 dias de atraso
        resultado = sem_fatores_de_risco(tabela_exemplo())
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado.iloc[0]["cancelou"], 0)

    def test_limites_exatos_continuam_dentro(self):
        # 4 ligacoes e 20 dias de atraso ainda nao contam como fator de risco
        tabela = pd.DataFrame(
            {
                "duracao_contrato": ["Annual"],
                "ligacoes_callcenter": [4],
                "dias_atraso": [20],
                "cancelou": [0],
            }
        )
        self.assertEqual(len(sem_fatores_de_risco(tabela)), 1)


if __name__ == "__main__":
    unittest.main()
