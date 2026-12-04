"""Package the offline builder; requires local native tools, Python and source."""
from pathlib import Path
import argparse,shutil,zipfile,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--tools',type=Path,required=True);p.add_argument('--python',type=Path,required=True);p.add_argument('--cxitool-source',type=Path,required=True);a=p.parse_args()
 out=a.output.resolve()
 if out.exists():raise ValueError('Use a fresh folder')
 if digest(a.python)!='4acbed6dd1c744b0376e3b1cf57ce906f9dc9e95e68824584c8099a63025a3c3':raise ValueError('Unexpected Python archive')
 out.mkdir(parents=True)
 for name in ('tools','assets','metadata','localization','docs','licenses'):
  shutil.copytree(ROOT/name,out/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
 shutil.copy2(ROOT/'AP-VIET-HOA.cmd',out/'AP-VIET-HOA.cmd')
 shutil.copy2(ROOT/'THIRD-PARTY.md',out/'GHI-CONG.txt')
 shutil.copy2(a.tools/'makerom-source.zip',out/'MAKEROM-SOURCE.zip')
 shutil.copy2(ROOT/'docs/HUONG-DAN-WINDOWS.txt',out/'HUONG-DAN.txt')
 (out/'GOC').mkdir();(out/'GOC/BO-FILE-GOC-VAO-DAY.txt').write_text('Bo ro3ds.3dsx GOC cua RO 3DS 0.129.1 vao thu muc nay.\n')
 (out/'bin').mkdir()
 for name in ('cxitool.exe','makerom.exe'):shutil.copy2(a.tools/name,out/'bin'/name)
 with zipfile.ZipFile(a.python) as z:z.extractall(out/'runtime')
 pth=out/'runtime/python312._pth';pth.write_text(pth.read_text()+'\n../tools\n',encoding='utf-8')
 # Full corresponding cxitool source, including bundled libraries and headers.
 with zipfile.ZipFile(out/'CXXITOOL-SOURCE.zip','w',zipfile.ZIP_DEFLATED) as z:
  files={}
  for f in sorted(a.cxitool_source.rglob('*')):
   rel=f.relative_to(a.cxitool_source)
   if f.is_file() and not set(rel.parts)&{'.git','local-build'}:
    z.write(f,rel.as_posix());files[rel.as_posix()]=digest(f)
  z.writestr('SOURCE-PIN.json',json.dumps(dict(commit='26a73b75d37db9c5be2e6ea172ddfc0c6f278bea',files=files),indent=2))
 (out/'CXXITOOL-SOURCE.txt').write_text('Upstream devkitPro/3dstools commit 26a73b75d37db9c5be2e6ea172ddfc0c6f278bea.\nLocal change: sizeof(hdr) -> sizeof(exh) when zeroing ExHeader.\nRebuild: python tools/build_cxitool.py --source <extracted-source> --out <fresh-dir> --windows\nRequires MinGW-w64 gcc/g++/windres; SOURCE-PIN.json verifies archive contents.\n',encoding='utf-8')
 (out/'SHA256SUMS.txt').write_text(''.join(digest(f)+'  '+f.relative_to(out).as_posix()+'\n' for f in sorted(out.rglob('*')) if f.is_file()),encoding='utf-8')
 print(out)
if __name__=='__main__':main()
