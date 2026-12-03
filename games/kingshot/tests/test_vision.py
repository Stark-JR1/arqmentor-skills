import unittest
from vision import classify,extract,summarize
class TestAnalysis(unittest.TestCase):
 def test_commercial(self):
  for text in ['R$ 9,90','4.99$','VIP','Oferta','GEMAS','checkout','Monthly Card','£1']:
   with self.subTest(text=text):
    r=classify(text);self.assertEqual(r['status'],'STOP_COMMERCIAL_OR_CURRENCY');self.assertFalse(r['authorized_device_action'])
 def test_unknown(self):
  for text in ['', 'herois','xyz']:
   self.assertEqual(classify(text)['status'],'UNKNOWN')
 def test_growth(self):
  r=classify('Crescimento\nMissões Principais\nMissões Secundárias')
  self.assertEqual(r['candidate'],'growth');self.assertFalse(r['authorized_device_action'])
 def test_no_override(self):
  r=classify('Crescimento Missões Principais Comprar')
  self.assertEqual(r['status'],'STOP_COMMERCIAL_OR_CURRENCY')
 def test_numbers(self):
  r=summarize([{'text':'Armazem 12/13 2.4M 12:30','confidence':80,'bbox':[0,0,100,20]}])
  self.assertIn('12/13',r[0]['numeric_candidates']);self.assertFalse(r[0]['verified'])
 def test_tsv(self):
  t='page_num\tblock_num\tpar_num\tline_num\tleft\ttop\twidth\theight\tconf\ttext\n1\t1\t1\t1\t20\t30\t40\t10\t90\tHello\n'
  self.assertEqual(extract(t,2)[0]['bbox'],[10,15,30,20])
if __name__=='__main__':unittest.main()
