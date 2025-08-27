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
        _SRC = "n=int(input())\nd={}\nd1={}\nfor i in range(n):\n  a,b=list(map(int,input().split()))\n  d[a]=b\n  d1[b]=a\nr=[0]*n\nfront=0\ni=1\nwhile i<n:\n  r[i] = d.get(front)\n  front = r[i]\n  i += 2\nfor f in list(d.keys()):\n  if d1.get(f) == None:\n    front = f\n    break\nr[0]=front\ni=2\nwhile i<n:\n  r[i] = d.get(front)\n  front = r[i]\n  i += 2\nprint(*r)\n\n"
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
