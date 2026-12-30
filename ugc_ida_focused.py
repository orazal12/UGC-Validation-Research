"""Collect focused, read-only UGC evidence from an IDA database via IDA Nexus.

Uses the installed official IDA MCP project's Python environment. It avoids a
whole-executable autoanalysis barrier; resulting reference coverage is partial.
"""
import argparse
import json
from pathlib import Path

from ida_nexus import DatabaseHandle, DatabaseOpenOptions


CODE = r'''
import json, re, struct
targets = [
    'UGCValidationService', 'GetEditableMeshTriCount',
    'ValidateEditableMeshVertColors', 'ValidateEditableMeshTriangleArea',
    'GetValidationRules', 'IsEditableMeshNumCoplanarIntersectionsOverLimit',
]
rows = []
segments = []
for seg in db.segments.get_all():
    name = db.segments.get_name(seg)
    segments.append({'name': name, 'start': hex(seg.start_ea), 'end': hex(seg.end_ea)})
    if name not in ('.rdata', '.data'):
        continue
    data = db.bytes.get_bytes_at(seg.start_ea, seg.end_ea - seg.start_ea)
    if data is None:
        continue
    for target in targets:
        needle = target.encode() + b'\0'
        offset = data.find(needle)
        while offset != -1:
            if offset == 0 or data[offset-1] == 0:
                address = seg.start_ea + offset
                xrefs = []
                for x in db.xrefs.to_item(address):
                    func = db.functions.get_at(x.from_ea)
                    xrefs.append({'from': hex(x.from_ea), 'to': hex(x.to_ea),
                                  'function': hex(func.start_ea) if func else None,
                                  'function_name': db.functions.get_name(func) if func else None})
                rows.append({'string': target, 'address': hex(address), 'ida_xrefs': xrefs, 'rip_lea_references': []})
            offset = data.find(needle, offset+1)
by_address = {int(row['address'],16): row for row in rows}
for seg in db.segments.get_all():
    if db.segments.get_name(seg) != '.text':
        continue
    data = db.bytes.get_bytes_at(seg.start_ea, seg.end_ea-seg.start_ea)
    if data is None:
        continue
    # Candidate x64 LEA reg,[RIP+disp32] byte patterns. This is not a substitute
    # for decoding instruction boundaries; retain candidates for confirmation.
    for match in re.finditer(rb'[\x48-\x4f]\x8d[\x05\x0d\x15\x1d\x25\x2d\x35\x3d]....',data,re.S):
        ea=seg.start_ea+match.start()
        target=ea+7+struct.unpack_from('<i',data,match.start()+3)[0]
        if target in by_address:
            func=db.functions.get_at(ea)
            by_address[target]['rip_lea_references'].append({
                'from':hex(ea), 'function':hex(func.start_ea) if func else None,
                'function_name':db.functions.get_name(func) if func else None,
            })
print(json.dumps({'base':hex(db.base_address), 'segments':segments, 'targets':rows}))
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('database', type=Path)
    parser.add_argument('output', type=Path)
    args=parser.parse_args()
    with DatabaseHandle.open(str(args.database), options=DatabaseOpenOptions(auto_analysis=False, startup_timeout=240)) as handle:
        result=handle.execute_python(CODE,timeout=90)
        args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
        if result.get('stderr'):
            print(result['stderr'])
        if result.get('stdout'):
            payload=json.loads(result['stdout'])
            print(json.dumps(payload,indent=2))


if __name__ == '__main__':
    main()
