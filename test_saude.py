import unittest
from saude import avaliar, serie, CENARIOS

class Teste(unittest.TestCase):
    def test_limites(self):
        d = serie('SRV-01',CENARIOS[0])
        self.assertEqual(avaliar(d)[2],[])
        for x in d[-3:]:
            x['livre']=15
        self.assertEqual(avaliar(d)[0],'Atenção')
        d[-1]['livre']=None
        self.assertEqual(avaliar(d)[0],'Sem dados')
        self.assertEqual(avaliar([])[0],'Sem dados')

    def test_coleta(self):
        d=serie('AP-02',CENARIOS[2])
        self.assertEqual(avaliar(d,validade=11,disco=False)[0],'Saudável')
        self.assertEqual(avaliar(d,validade=10,disco=False)[0],'Sem dados')

    def test_recuperacao(self):
        d=serie('SRV-01',CENARIOS[1])
        estado,n,h=avaliar(d)
        self.assertEqual((estado,n),('Crítico',5))
        self.assertEqual([i for i,_ in h],[6,7,13])
        self.assertEqual(avaliar(d,janela=6)[0],'Saudável')
