from streamlit.testing.v1 import AppTest
import unittest
from saude import CENARIOS

class Interface(unittest.TestCase):
    def test_telas(self):
        a=AppTest.from_file('app.py',default_timeout=15).run()
        self.assertIn('Crítico',a.info[0].value)
        a.slider[1].set_value(6).run()
        self.assertEqual(a.metric[1].value,'0')
        a.radio[0].set_value(CENARIOS[0]).run()
        self.assertEqual(a.metric[0].value,'4 de 4')
        a.radio[0].set_value(CENARIOS[2]).run()
        self.assertEqual(a.metric[2].value,'1')
        a.selectbox[0].select('AP-02').run()
        self.assertIn('vencida',a.info[-1].value)
        self.assertFalse(a.exception)
