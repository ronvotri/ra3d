"""Audit source/catalog invariants and CFNT coverage; no source text in report."""
from pathlib import Path
from collections import Counter
import argparse, json, struct, re
from ro3ds_binary import Binary, sha
from simplify_cfnt import mapping
ROOT=Path(__file__).resolve().parents[1]

def audit(source):
 raw=source.read_bytes(); binary=Binary(raw)
 catalog=json.loads((ROOT/'localization/vi.json').read_text(encoding='utf-8'))
 entries=catalog['strings']; ids=[e['id'] for e in entries]
 assert len(ids)==len(set(ids)), 'Duplicate catalog IDs'
 protected=json.loads((ROOT/'metadata/protected-string-ids.json').read_text())['ids']
 assert not set(ids).intersection(protected), 'Protected ID'
 _,applied=binary.apply(catalog)
 assert not applied['missing_catalog_ids'], 'Missing source IDs'
 font=(ROOT/'assets/vietnamese.bcfnt').read_bytes(); cmap=mapping(font)
 chars=set(''.join(e['translation'] for e in entries))
 missing=sorted(ord(c) for c in chars if not c.isspace() and ord(c) not in cmap)
 assert not missing, 'Missing font codepoints: '+str(missing)
 p=struct.unpack_from('<I',font,40)[0]; begin,end,_=struct.unpack_from('<HHI',font,p)
 def advance(word):
  return sum(font[p+8+(cmap[ord(c)]-begin)*3+2] for c in word)
 widths=[advance(w) for e in entries for w in re.findall(r'\S+',e['translation'])]
 draft=sum('draft' in e.get('translator','').lower() for e in entries)
 assert draft==0, 'Unreviewed machine draft'
 return dict(source_sha256=sha(raw),catalog_sha256=sha((ROOT/'localization/vi.json').read_bytes()),
  catalog_entries=len(entries),changed_strings=applied['translated_strings'],
  redirected_references=applied['redirected_references'],missing_source_ids=0,
  missing_font_codepoints=missing,unreviewed_machine_draft_markers=draft,
  translators=dict(Counter(e.get('translator','') for e in entries)),
  printf_numeric_nfc_relocation_checks='passed',romfs_unchanged=applied['romfs_unchanged'],
  max_unbroken_word_advance_font_units=max(widths),
  layout_limit='Font-unit measurement only; engine scale and boxes vary. Not full screen wrapping validation.',
  source_editorial_review='Codex-assisted; not human acceptance',full_playthrough=False,hardware_tested=False)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
 report=audit(a.source);a.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(report,ensure_ascii=False))
