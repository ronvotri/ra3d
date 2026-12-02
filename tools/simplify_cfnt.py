"""Consolidate CFNT CMAP blocks, preserving every codepoint/glyph mapping."""
import struct,argparse
from pathlib import Path
def mapping(b):
 p=struct.unpack_from('<I',b,44)[0];out={};seen=set()
 while p:
  if p in seen:raise ValueError('CMAP loop')
  seen.add(p);begin,end,kind,res,next=struct.unpack_from('<4HI',b,p)
  if kind==0:
   off=struct.unpack_from('<H',b,p+12)[0];out.update((c,off+c-begin) for c in range(begin,end+1))
  elif kind==1:
   vals=struct.unpack_from('<'+str(end-begin+1)+'H',b,p+12);out.update((c,v) for c,v in zip(range(begin,end+1),vals) if v!=0xffff)
  elif kind==2:
   n=struct.unpack_from('<H',b,p+12)[0]
   for i in range(n):c,v=struct.unpack_from('<2H',b,p+14+i*4);out[c]=v
  else:raise ValueError('Unknown CMAP method')
  p=next
 return out
def simplify(b):
 m=mapping(b);cmap=struct.unpack_from('<I',b,44)[0];start=cmap-8
 payload=struct.pack('<4HIH',min(m),max(m),2,0,0,len(m))+b''.join(struct.pack('<2H',c,v) for c,v in sorted(m.items()))
 payload+=bytes((-len(payload))%4);out=bytearray(b[:start])+b'CMAP'+struct.pack('<I',len(payload)+8)+payload
 struct.pack_into('<I',out,12,len(out));struct.pack_into('<I',out,16,4)
 assert mapping(out)==m;return bytes(out)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path);a=p.parse_args();a.output.write_bytes(simplify(a.input.read_bytes()))
