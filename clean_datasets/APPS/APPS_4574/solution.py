import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "n=int(input())\na=[int(i) for i in input().split()]\n\n\na.sort()\n\ncount=0\n\n\ndef get_num(a):\n    count=1\n    taishou = a.pop()\n    while a!=[]:\n        second=a.pop()\n        if taishou==second:\n            count+=1\n        else:\n            a.append(second)\n            break\n    if count==1:\n        return taishou,0\n    elif count==2 or count==3:\n        return taishou,1\n    else:\n        return taishou,2\n\none=0\ntwo=0\n\n\nwhile a!=[] and (one==0 or two==0):\n    hen,length=get_num(a)\n    if length==1:\n        if one==0:\n            one=hen\n        else:\n            two=hen\n    elif length==2:\n        if one==0:\n            one=hen\n            two=hen\n        else:\n            two=hen\n\nprint((one*two))\n\n"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
