"""Rebase an independent Vietnamese catalog, keeping translations by source hash.

The report contains original game strings and must remain local/private.
"""
import argparse,json
from pathlib import Path
from ro3ds_binary import Binary,sha
def main():
 p=argparse.ArgumentParser();p.add_argument('binary',type=Path);p.add_argument('catalog',type=Path);p.add_argument('--report',type=Path,required=True);a=p.parse_args()
 b=Binary(a.binary.read_bytes());source=b.strings();catalog=json.loads(a.catalog.read_text(encoding='utf-8'));known={r['id']:r for r in catalog['strings']}
 retained=[k for k in known if k in source];missing=[k for k in known if k not in source]
 fresh=[r for k,r in source.items() if k not in known]
 report=dict(source_sha256=sha(b.b),retained=retained,missing=missing,new_strings=fresh,catalog_not_overwritten=True,missing_requires_manual_review=True)
 a.report.parent.mkdir(parents=True,exist_ok=True);a.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(dict(retained=len(retained),missing=len(missing),new_candidates=len(fresh),note='Candidates include technical strings and false positives; do not bulk replace them.'),ensure_ascii=False))
if __name__=='__main__':main()
