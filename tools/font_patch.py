"""Replace only a fingerprinted libctru fontEnsureMapped with a private CFNT.

The font is allocated in the existing linear allocator for GPU-readable sheets.
Nothing is installed to NAND and no system/shared font is modified.
"""
from pathlib import Path
import struct,json,argparse,hashlib
from ro3ds_binary import Binary,sha

def sections(path):
 b=path.read_bytes();assert b[:5]==b'\x7fELF\x01'
 off=struct.unpack_from('<I',b,32)[0];ents,num,names=struct.unpack_from('<3H',b,46)
 headers=[struct.unpack_from('<10I',b,off+i*ents) for i in range(num)]
 h=headers[names];strings=b[h[4]:h[4]+h[5]];out={}
 for h in headers:
  n=strings[h[0]:].split(b'\0',1)[0].decode();out[n]=b[h[4]:h[4]+h[5]]
 return out

def locate(binary,obj,function):
 if obj.suffix=='.json':
  entry=json.loads(obj.read_text())['functions'][function];t=bytes.fromhex(entry['bytes_hex']);mask=set(entry['masked_offsets'])
 else:
  ss=sections(obj);key='.text.'+function;t=ss[key];rel=ss.get('.rel'+key,b'');mask=set()
  for i in range(0,len(rel),8):
   off,info=struct.unpack_from('<2I',rel,i);mask.update(range(off,off+4))
 spans=[];start=0
 for i in range(len(t)+1):
  if i==len(t) or i in mask:
   if start<i:spans.append((start,i))
   start=i+1
 lo,hi=max(spans,key=lambda s:s[1]-s[0]);seed=t[lo:hi]
 if len(seed)<16:raise ValueError('Function fingerprint too short')
 code=binary.b[binary.fo[0]:binary.fo[0]+binary.cs];pos=0;matches=[]
 while True:
  p=code.find(seed,pos)
  if p<0:break
  begin=p-lo
  if begin>=0 and all(code[begin+a:begin+z]==t[a:z] for a,z in spans):matches.append(begin)
  pos=p+1
 if len(matches)!=1:raise ValueError(function+': unsupported toolchain/game build; fingerprint matches '+str(len(matches)))
 return matches[0],len(t),sha(t)

def branch(at,to,link=False,cond=14):
 delta=to-at-8
 if delta%4 or not -(1<<25)<=delta<(1<<25):raise ValueError('ARM branch out of range')
 return (cond<<28)|(0x0b000000 if link else 0x0a000000)|((delta>>2)&0xffffff)

def apply(b,font,font_obj,linear_obj):
 x=Binary(b)
 if x.bs:raise ValueError('Apply text pool first to materialize the original BSS')
 ensure,sz,finger=locate(x,font_obj,'fontEnsureMapped')
 linear,_,_=locate(x,linear_obj,'linearMemAlign')
 if sz!=0x9c:raise ValueError('Unexpected ensureMapped size')
 base=x.fo[0]+ensure
 refs={r[0]:r for r in x.relocations}
 if base+0x90 not in refs or base+0x94 not in refs:raise ValueError('Missing font pointer relocations')
 for o in (0x90,0x94):
  loc,target,sub,kind=refs[base+o]
  if sub or kind:raise ValueError('Font pointer relocation is not absolute')
 if font[:4]!=b'CFNT':raise ValueError('Expected CFNT font')
 cwdh,cmap=struct.unpack_from('<2I',font,40)
 if struct.unpack_from('<I',font,cwdh+4)[0] or struct.unpack_from('<I',font,cmap+8)[0]:raise ValueError('Font must have one CWDH and one CMAP block')
 pad=(-x.ds)%4;blob=font+bytes((-len(font))%4);address=x.va[2]+x.ds+pad
 extra=bytes(pad)+blob;out=bytearray(b[:x.end])+extra+b[x.end:]
 struct.pack_into('<I',out,24,x.ds+len(extra))
 for o in (32,40):struct.pack_into('<I',out,o,struct.unpack_from('<I',b,o)[0]+len(extra))
 code={0:0xe92d4070,4:0xe59f4084,8:0xe5940000,0xc:0xe3500000,
  0x10:branch(ensure+0x10,ensure+0x7c,cond=1),0x14:0xe59f007c,0x18:0xe3a01080,
  0x1c:branch(ensure+0x1c,linear,link=True),0x20:0xe3500000,
  0x24:branch(ensure+0x24,ensure+0x84,cond=0),0x28:0xe1a05000,0x2c:0xe1a06000,
  0x30:0xe59f105c,0x34:0xe59f205c,0x38:0xe4913004,0x3c:0xe4863004,
  0x40:0xe2522004,0x44:branch(ensure+0x44,ensure+0x38,cond=1),
  0x48:0xe5951024,0x4c:0xe0851001,0x50:0xe5851024,
  0x54:0xe5912014,0x58:0xe0852002,0x5c:0xe5812014,
  0x60:0xe5951028,0x64:0xe0851001,0x68:0xe5851028,
  0x6c:0xe595102c,0x70:0xe0851001,0x74:0xe585102c,
  0x78:0xe5845000,0x7c:0xe3a00000,0x80:0xe8bd8070,0x84:0xe3e00000,0x88:0xe8bd8070}
 for off in range(0,0x90,4):struct.pack_into('<I',out,base+off,code.get(off,0xe1a00000))
 struct.pack_into('<I',out,base+0x94,address);struct.pack_into('<I',out,base+0x98,len(blob))
 y=Binary(out);assert out[y.romfs_off:]==b[x.romfs_off:]
 report=dict(source_sha256=sha(b),target_sha256=sha(out),font_sha256=sha(font),font_bytes=len(font),font_ensure_offset=ensure,linear_allocator_offset=linear,matched_function_fingerprint=finger,gpu_linear_font_allocation=True,system_font_or_nand_modified=False,romfs_unchanged=True,hardware_tested=False)
 return bytes(out),report

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('font',type=Path);p.add_argument('--font-object',type=Path,required=True);p.add_argument('--linear-object',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 if a.out.exists():raise ValueError('Use a fresh output')
 out,report=apply(a.input.read_bytes(),a.font.read_bytes(),a.font_object,a.linear_object);a.out.write_bytes(out);a.out.with_suffix('.font-report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
