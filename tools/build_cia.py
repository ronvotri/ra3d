"""Local CIA builder. Catalog/font are independent; input and saves are read-only."""
from pathlib import Path
import argparse,json,subprocess,hashlib,struct,shutil,sys
from ro3ds_binary import Binary,sha
from font_patch import apply as apply_font
ROOT=Path(__file__).resolve().parents[1]
TITLE='000400000F565700'

def inspect_cia(path):
 b=path.read_bytes()
 if len(b)<0x2020:raise ValueError('Truncated CIA')
 header=struct.unpack_from('<I',b)[0];cert,ticket,tmd,meta=struct.unpack_from('<4I',b,8);content_size=struct.unpack_from('<Q',b,24)[0]
 align=lambda n:(n+63)&~63
 content=align(align(align(align(header)+cert)+ticket)+tmd)
 if content+content_size>len(b) or b[content+0x100:content+0x104]!=b'NCCH':raise ValueError('Invalid CIA content')
 title=struct.unpack_from('<Q',b,content+0x118)[0]
 if title!=int(TITLE,16):raise ValueError('CIA Title ID changed')
 return dict(file=path.name,size=len(b),sha256=sha(b),title_id=TITLE,content_size=content_size)

def update_smdh(b,version):
 out=bytearray(b);x=Binary(b);o=x.icon_off
 if out[o:o+4]!=b'SMDH':raise ValueError('Missing SMDH')
 def field(text,bytesize):
  data=text.encode('utf-16le')
  if len(data)>bytesize-2:raise ValueError('SMDH text too long')
  return data+bytes(bytesize-len(data))
 for lang in range(16):
  at=o+8+lang*512
  out[at:at+512]=field('RO 3DS Viet hoa',128)+field('Ragnarok 3DS '+version+' - Viet hoa boi Votri Valley',256)+field('RO3DS / Votri Valley',128)
 return bytes(out)

def build(source,output,tools,accept_update=False):
 source=source.resolve();output=output.resolve();tools=tools.resolve()
 if output.exists():raise ValueError('Output exists. Use a fresh folder; existing data/save will never be overwritten.')
 if output==source or source.is_relative_to(output):raise ValueError('Input must stay outside output')
 raw=source.read_bytes();catalog=json.loads((ROOT/'localization/vi.json').read_text(encoding='utf-8'))
 protected=set(json.loads((ROOT/'metadata/protected-string-ids.json').read_text())['ids'])
 if protected.intersection(e['id'] for e in catalog['strings']):raise ValueError('Catalog contains protected file-format/protocol IDs')
 support=json.loads((ROOT/'metadata/supported-builds.json').read_text());known=sha(raw) in support['source_sha256']
 rows=Binary(raw).strings();missing=[e['id'] for e in catalog['strings'] if e['id'] not in rows]
 if (not known or missing) and not accept_update:
  report=output.with_suffix('.update-review.json');report.parent.mkdir(parents=True,exist_ok=True);report.write_text(json.dumps(dict(source_sha256=sha(raw),known_build=known,missing_catalog_ids=missing,requires_review=True),indent=2)+'\n')
  raise ValueError('New/changed game build requires review. Original untouched. See '+str(report))
 translated,text_report=Binary(raw).apply(catalog)
 template=ROOT/'metadata/libctru-2.7.0-fingerprints.json'
 font=(ROOT/'assets/vietnamese.bcfnt').read_bytes();translated,font_report=apply_font(translated,font,template,template)
 source_version=support.get('versions',{}).get(sha(raw),'unknown-reviewed')
 translated=update_smdh(translated,source_version)
 x=Binary(raw);y=Binary(translated);assert raw[x.romfs_off:]==translated[y.romfs_off:]
 output.mkdir(parents=True);stage=output/'build';stage.mkdir()
 binary=stage/'ro3ds.3dsx';binary.write_bytes(translated);cxi=stage/'ro3ds.cxi';cia=output/'cia/RO3DS-VotriValley.cia';cia.parent.mkdir()
 ext='.exe' if sys.platform=='win32' else ''
 subprocess.run([str(tools/('cxitool'+ext)),'-n','RO3DS','-c','CTR-H-R3VV','-t',TITLE,'-s',str(ROOT/'assets/cia-settings.yml'),'-b',str(ROOT/'assets/banner.bnr'),str(binary),str(cxi)],check=True)
 subprocess.run([str(tools/('makerom'+ext)),'-f','cia','-o',str(cia),'-content',str(cxi)+':0:0','-ver','3','-target','t','-ignoresign'],check=True)
 artifact=inspect_cia(cia);dest=output/'3ds/ro3ds';dest.mkdir(parents=True);shutil.copy2(binary,dest/'ro3ds.3dsx')
 manifest=dict(version='RO3DS-'+source_version+'-VV-0.3-ICONS',source_sha256=sha(raw),catalog_sha256=sha((ROOT/'localization/vi.json').read_bytes()),text=text_report,font=font_report,icon_metadata_updated=True,artifacts=[artifact,dict(file='3ds/ro3ds/ro3ds.3dsx',size=len(translated),sha256=sha(translated))],input_untouched=source.read_bytes()==raw,romfs_unchanged=True,save_settings_path='/3ds/ro3ds',save_settings_included=False,hardware_tested=False,fully_reviewed=False,source_text_editorial_review=True,audio_requires_sd_dsp_firmware=True)
 (output/'BUILD-INFO.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 for name in ('HUONG-DAN.txt','LOG-CAP-NHAT.txt','AM-THANH.txt'):shutil.copy2(ROOT/'docs'/name,output/name)
 (output/'SHA256SUMS.txt').write_text(artifact['sha256']+'  cia/'+cia.name+'\n'+sha(translated)+'  3ds/ro3ds/ro3ds.3dsx\n')
 print(json.dumps(dict(cia=str(cia),strings=text_report['translated_strings'],hardware_tested=False),ensure_ascii=False));return manifest

def main():
 p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('--output',type=Path,required=True);p.add_argument('--tools',type=Path,required=True);p.add_argument('--accept-reviewed-update',action='store_true');a=p.parse_args()
 build(a.source,a.output,a.tools,a.accept_reviewed_update)
if __name__=='__main__':main()
