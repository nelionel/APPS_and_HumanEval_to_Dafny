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
        _SRC = "from math import ceil\n\np,x,y = map(int, input().split())\nh = x\nwhile h >=y:\n    h-=50\nh+=50\nfor i in range(h, 10000000000, 50):\n    u = (i//50)%475\n    d = []\n    for j in range(25):\n        u = (u * 96 + 42)%475\n        d.append(26 + u)\n    if p in d:\n        k = i\n        break\nif k-x>0:\n    print(ceil((k-x)/100))\nelse:\n    print(0)"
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
