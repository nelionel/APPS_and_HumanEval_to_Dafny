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
        _SRC = "n,m = map(int,input().split())\nbox = list(map(int,input().split()))\nmularr = []\nqueries = list(map(int,input().split()))\nqm = max(queries)\ncnt = 0\nmularr.append([box[0],1])\ncandy = box[0]\nfor b in box[1:]:\n    if b == 1:\n     mularr[-1][1] +=1\n    else:\n     candy *= b\n     mularr.append([candy,1])\n    if qm <= candy:\n     break\n#print(mularr)\nfor query in queries:\n    cnt = n\n    test = query\n    test-=1\n    for k,v in mularr:\n     #print(mularr[m],test)\n     add = (test//k)*v\n     cnt+=add\n    print(cnt)"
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
