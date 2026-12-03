import unittest,io
from unittest.mock import patch
from PIL import Image
from monitor import foreground,capture
GOOD=b'mResumedActivity: ActivityRecord{1 u0 com.run.tower.defense/.Main t1}'
OTHER=b'mResumedActivity: ActivityRecord{1 u0 com.android.settings/.Main t1}'
class Monitor(unittest.TestCase):
 def test_package_exact(self):
  self.assertTrue(foreground(GOOD.decode()))
  for x in ['',OTHER.decode(),GOOD.decode()+ '\n'+OTHER.decode(),GOOD.decode().replace('defense/','defense.fake/')]:
   self.assertFalse(foreground(x))
 def test_focus_change_discards(self):
  with patch('monitor.adb_call',side_effect=[GOOD,b'data',OTHER]) as mocked:
   with self.assertRaises(RuntimeError):capture('adb','test')
   self.assertEqual(mocked.call_count,3)
 def test_bad_focus_no_screenshot(self):
  with patch('monitor.adb_call',return_value=OTHER) as mocked:
   with self.assertRaises(RuntimeError):capture('adb','test')
   self.assertEqual(mocked.call_count,1)
 def test_png(self):
  buf=io.BytesIO(); Image.new('RGB',(12,12)).save(buf,format='PNG')
  with patch('monitor.adb_call',side_effect=[GOOD,buf.getvalue(),GOOD]) as mocked:
   self.assertEqual(capture('adb','test'),buf.getvalue())
   self.assertEqual(mocked.call_args_list[1].args[-3:],('exec-out','screencap','-p'))
