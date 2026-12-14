"""Audit the longest contiguous locale table and item-label lengths without storing source text."""
import argparse, json, struct, re
from pathlib import Path
from ro3ds_binary import Binary, text_id, sha
from simplify_cfnt import mapping
ROOT=Path(__file__).resolve().parents[1]

def table(b):
    refs={loc:t for loc,t,*_ in b.relocations if b.fo[1]<=loc<b.fo[2]}
    groups=[]
    for loc in sorted(refs):
        if loc-4 in refs or loc+4 not in refs: continue
        a,btext=b.read_string(refs[loc]),b.read_string(refs[loc+4])
        if not a or not btext or len(a.encode())!=struct.unpack_from('<I',b.b,loc-4)[0]:continue
        if not groups or loc-groups[-1][-1][0]>64: groups.append([])
        groups[-1].append((loc,a,btext))
    return max(groups,key=len)

def check(source):
    b=Binary(source.read_bytes())
    catalog=json.loads((ROOT/'localization/vi.json').read_bytes())
    assert sha(b.b) in json.loads((ROOT/'metadata/supported-builds.json').read_bytes())['source_sha256']
    rows=table(b)
    assert len(rows)==catalog['author_locale_pairs']
    values={e['id']:e['translation'] for e in catalog['strings']}
    ids={text_id(s) for _,a,z in rows for s in (a,z)}
    assert ids<=values.keys(), 'Unmapped locale IDs'
    font=(ROOT/'assets/vietnamese.bcfnt').read_bytes()
    cmap=mapping(font)
    p=struct.unpack_from('<I',font,40)[0]
    lo=struct.unpack_from('<H',font,p)[0]
    def width(t):
        return sum(font[p+8+(cmap[ord(c)]-lo)*3+2] for c in t if c not in '\r\n\t')
    slotted=[]
    for k,row in b.strings().items():
        if k not in values:continue
        m=re.search(r' \[\d+\]$',row['source'])
        if m:
            assert values[k].endswith(m[0]),k
            slotted.append(width(values[k]))
    return dict(locale_pairs=len(rows),unmapped_pairs=0,unique_locale_ids=len(ids),
                standalone_catalog_entries=len(values)-len(ids),slotted_labels_checked=len(slotted),
                longest_slotted_label_font_units=max(slotted),full_screen_layout_verified=False)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('source',type=Path)
    print(json.dumps(check(parser.parse_args().source)))
