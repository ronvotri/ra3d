import sys,struct,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from ro3ds_binary import Binary,text_id,format_tokens

def fixture(text='Play'):
 hdr=bytearray(struct.pack('<4sHH6I3I',b'3DSX',44,8,0,0,16,32,32,16,0,16,0))
 counts=struct.pack('<6I',1,0,0,0,0,0);code=struct.pack('<4I',4096,4096,0,0)
 ro=text.encode()+b'\0';ro+=bytes(32-len(ro));data=bytes(range(16));rel=struct.pack('<2H',0,1)
 out=hdr+counts+code+ro+data+rel;struct.pack_into('<I',out,32,len(out));out+=b'SMDH'+bytes(12);struct.pack_into('<I',out,40,len(out));out+=b'asset-unchanged';return bytes(out)
def catalog(s,t):return dict(strings=[dict(id=text_id(s),translation=t,status='translated')])

class RelocationSafety(unittest.TestCase):
 def test_long_utf8_preserves_source_nonpointer_and_assets(self):
  original=fixture();x=Binary(original);translation='Chơi cùng đồng đội trên máy Nintendo'
  result,report=x.apply(catalog('Play',translation));y=Binary(result)
  self.assertEqual(original,fixture());self.assertEqual(struct.unpack_from('<I',result,x.fo[0]+4)[0],4096)
  self.assertEqual(result[y.romfs_off:],original[x.romfs_off:]);self.assertEqual(report['redirected_references'],1)
  target=struct.unpack_from('<I',result,x.fo[0])[0];p=y.fo[2]+target-y.va[2]
  self.assertEqual(result[p:p+len(translation.encode())],translation.encode())
 def test_original_bss_stays_zero_and_pool_is_beyond_bss(self):
  x=Binary(fixture());out,r=x.apply(catalog('Play','Chơi'));y=Binary(out)
  self.assertEqual(y.bs,0);self.assertEqual(out[x.end:x.end+x.bs],bytes(x.bs))
  target=struct.unpack_from('<I',out,x.fo[0])[0];self.assertGreaterEqual(target,x.va[2]+x.ds)
 def test_printf_mismatch_is_rejected(self):
  with self.assertRaisesRegex(ValueError,'placeholders'):Binary(fixture('Play %u')).apply(catalog('Play %u','Chơi %s'))
 def test_nfd_is_rejected(self):
  with self.assertRaises(ValueError):Binary(fixture()).apply(catalog('Play','Cho\u031bi'))
 def test_new_build_matches_text_not_offsets(self):
  x=Binary(fixture('Play'));out,r=x.apply(catalog('Play','Chơi'));self.assertEqual(r['translated_strings'],1)
  with self.assertRaisesRegex(ValueError,'No matching'):Binary(fixture('Continue')).apply(catalog('Play','Chơi'))
 def test_deterministic(self):
  x=Binary(fixture());self.assertEqual(x.apply(catalog('Play','Chơi')),x.apply(catalog('Play','Chơi')))
 def test_truncated_binary_is_rejected(self):
  with self.assertRaises((ValueError,struct.error)):Binary(fixture()[:65])
 def test_natural_percentage_does_not_create_a_printf_argument(self):
  self.assertEqual(format_tokens('30 % against Ghost'),[])
  self.assertEqual(format_tokens('Dano +40% a Holy'),[])
  self.assertEqual(format_tokens('Item %s: %u%%'),['%s','%u','%%'])
 def test_spanish_percentage_and_immunity(self):
  self.assertEqual(format_tokens('DEF +15% e inmunidad'),[])
  self.assertEqual(format_tokens('value % e'),['% e'])
 def test_changed_numeric_effect_is_rejected(self):
  with self.assertRaisesRegex(ValueError,'Numeric'):Binary(fixture('Gain 5 ATK')).apply(catalog('Gain 5 ATK','Tăng 6 ATK'))
 def test_content_signature_cannot_be_translated(self):
  with self.assertRaisesRegex(ValueError,'Protected'):Binary(fixture('RO3DS-CONTENT 1')).apply(catalog('RO3DS-CONTENT 1','RO3DS NỘI DUNG 1'))
if __name__=='__main__':unittest.main()
