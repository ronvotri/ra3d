"""Build pinned upstream cxitool locally; no game binaries are needed."""
from pathlib import Path
import argparse,subprocess,shutil,json
PIN='26a73b75d37db9c5be2e6ea172ddfc0c6f278bea'
def main():
 p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--windows',action='store_true');a=p.parse_args()
 source=a.source.resolve();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
 if (source/'.git').exists():commit=subprocess.check_output(['git','-C',str(source),'rev-parse','HEAD'],text=True).strip()
 else:
  # Distribution archive uses a complete per-file digest manifest instead of Git.
  marker=json.loads((source/'SOURCE-PIN.json').read_text())
  commit=marker['commit']
  import hashlib
  for name,expected in marker['files'].items():
   if hashlib.sha256((source/name).read_bytes()).hexdigest()!=expected:raise ValueError('Source archive changed: '+name)
 if commit!=PIN:raise ValueError('Unreviewed cxitool source revision')
 stage=out/'source'
 if stage.exists():raise ValueError('Use a fresh output directory')
 shutil.copytree(source,stage,ignore=shutil.ignore_patterns('.git','local-build'))
 cppfile=stage/'src/CxiBuilder.cpp';text=cppfile.read_text()
 old='memset(&exh, 0, sizeof(hdr));';new='memset(&exh, 0, sizeof(exh));'
 if old in text:cppfile.write_text(text.replace(old,new))
 elif new not in text:raise ValueError('ExHeader initialization anchor changed')
 prefix='x86_64-w64-mingw32-' if a.windows else '';objects=[]
 cfiles=[stage/'src/blz.c']+list((stage/'src/polarssl').glob('*.c'))+list((stage/'src/libyaml').glob('*.c'))
 cpp=['cxitool','CxiBuilder','CxiSettings','CxiExeFS','CxiRomFS','3dsx_loader','crypto','YamlReader']
 for f in cfiles+[stage/'src'/f'{n}.cpp' for n in cpp]:
  obj=out/(f.parent.name+'-'+f.stem+'.o');objects.append(obj)
  subprocess.run([prefix+('gcc' if f.suffix=='.c' else 'g++'),'-O2','-I'+str(stage),'-I'+str(stage/'src'),'-I'+str(stage/'src/libyaml'),'-DPACKAGE_STRING="3dstools cxi-stuff, Votri Valley packaging"','-c',str(f),'-o',str(obj)],check=True,cwd=stage)
 if a.windows:
  manifest=out/'utf8.manifest';manifest.write_text('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0"><application xmlns="urn:schemas-microsoft-com:asm.v3"><windowsSettings><activeCodePage xmlns="http://schemas.microsoft.com/SMI/2019/WindowsSettings">UTF-8</activeCodePage></windowsSettings></application></assembly>')
  rc=out/'utf8.rc';rc.write_text('1 24 "utf8.manifest"\n');obj=out/'utf8.o';subprocess.run([prefix+'windres','-I'+str(out),str(rc),str(obj)],check=True);objects.append(obj)
 executable=out/('cxitool.exe' if a.windows else 'cxitool');flags=['-static','-static-libgcc','-static-libstdc++'] if a.windows else []
 subprocess.run([prefix+'g++',*flags,*map(str,objects),'-o',str(executable)],check=True)
 (out/'BUILD-SOURCE.json').write_text(json.dumps(dict(upstream='https://github.com/devkitPro/3dstools',commit=commit,local_patch='Zero sizeof(ExHeader), not sizeof(NcchHeader)',windows=a.windows),indent=2)+'\n')
 print(executable)
if __name__=='__main__':main()
