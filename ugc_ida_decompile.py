"""Decompile explicitly selected functions in the focused UGC IDA database."""
import argparse
import json
from pathlib import Path

from ida_nexus import DatabaseHandle, DatabaseOpenOptions


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('database',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('addresses',nargs='+',type=lambda value:int(value,0))
    args=parser.parse_args()
    code='''import json, ida_ua, ida_funcs
rows=[]
for address in ADDRESSES:
    func=db.functions.get_at(address)
    row={'requested':hex(address)}
    if func is None:
        ida_ua.create_insn(address)
        ida_funcs.add_func(address)
        func=db.functions.get_at(address)
    if func is None:
        row['error']='No containing function'
        rows.append(row)
        continue
    row.update({'start':hex(func.start_ea),'end':hex(func.end_ea),'name':db.functions.get_name(func)})
    if func.end_ea-func.start_ea>131072:
        row['error']='Function exceeds focused analysis size bound'
        rows.append(row)
        continue
    current=func.start_ea
    while current<func.end_ea:
        length=ida_ua.create_insn(current)
        if length<=0:
            row['decode_stopped_at']=hex(current)
            break
        current+=length
    try:
        row['pseudocode']='\\n'.join(db.pseudocode.get_text(func))
    except Exception as exc:
        row['error']=str(exc)
    rows.append(row)
print(json.dumps(rows))
'''.replace('ADDRESSES',repr(args.addresses))
    with DatabaseHandle.open(str(args.database),options=DatabaseOpenOptions(auto_analysis=False,startup_timeout=240)) as handle:
        result=handle.execute_python(code,timeout=120)
        args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
        if result.get('stderr'):
            print(result['stderr'])
        if result.get('stdout'):
            rows=json.loads(result['stdout'])
            for row in rows:
                print(json.dumps(row,indent=2))


if __name__=='__main__':
    main()
