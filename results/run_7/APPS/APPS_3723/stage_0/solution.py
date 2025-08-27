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
        _SRC = "n = int(input().strip())\na = [int(i) for i in input().strip().split()]\nf = [0 for i in range(max(a)+1)]\nl = len(f)\n\nfor i in a:\n  f[i]+=1\n\nif f[1]:\n  f[1]=1\n\nfor i in range(2,l):\n  for j in range(2*i,l,i):\n    f[i]+=f[j]\n\nprint(max(f))\n"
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
