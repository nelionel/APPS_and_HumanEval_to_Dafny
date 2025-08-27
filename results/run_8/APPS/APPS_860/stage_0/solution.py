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
        _SRC = "n=int(input())\nc=[[] for i in range(n)]\n[c[int(x)].append(i+1) for i,x in enumerate(input().split())]\ns=0;r=[]\nfor i in range(n):\n    while len(c[s])==0 and s>=0:\n        s-=3\n    if s<0:\n        print('Impossible')\n        break\n    else:\n        r+=[c[s].pop()]\n        s+=1\nelse:\n     print('Possible')\n     print(*r)"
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
