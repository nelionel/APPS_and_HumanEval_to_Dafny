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
        _SRC = "import sys\n\nN, M = map(int, input().split())\n\npm = [(i,j,k) for i in range(-1,2,2) for j in range(-1,2,2) for k in range(-1,2,2)]\nlst = []\n\nfor _ in range(N):\n  x,y,z = map(int, input().split())\n  lst.append((x,y,z))\n\nrlt = -sys.maxsize\nfor a,b,c in pm:\n  tmp = []\n  for x,y,z in lst:\n    tmp.append(a*x+b*y+c*z)\n  tmp.sort(reverse=True)\n  rlt = max(rlt, sum(tmp[:M]))\n  \nprint(rlt)"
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
