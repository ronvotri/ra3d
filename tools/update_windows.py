"""Offline Windows entry point. Never modifies the supplied game or SD card."""
from pathlib import Path
from datetime import datetime
import sys,traceback
from build_cia import build

def main():
 root=Path(__file__).resolve().parents[1]
 source=root/'GOC/ro3ds.3dsx'
 if not source.is_file():
  print('Thieu GOC/ro3ds.3dsx. Chep file GOC cua RO 3DS 0.135 vao do.');return 1
 output=root/('CHEP_VAO_THE_'+datetime.now().strftime('%Y%m%d_%H%M%S'))
 try:build(source,output,root/'bin')
 except Exception:
  report=root/'LOI-BUILD.txt';report.write_text(traceback.format_exc(),encoding='utf-8')
  print('Chua tao duoc CIA. Xem LOI-BUILD.txt va *.update-review.json. File goc giu nguyen.');return 1
 print('XONG: '+str(output));print('Chep 3ds va cia vao goc the; FBI cai CIA. Dung content 0.135, giu save cu.');return 0
if __name__=='__main__':sys.exit(main())
