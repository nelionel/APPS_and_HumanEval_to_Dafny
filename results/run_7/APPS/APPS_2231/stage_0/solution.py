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
        _SRC = "import sys\n\nrd = lambda : sys.stdin.readline().rstrip()\n\nt = int(rd())\nfor _ in range(t):\n    n = int(rd())\n    a = list(map(int, rd().split()))\n    b = []\n    res_a, res_b = 1, 1e18\n    \n    a = sorted(a)\n    i = 0\n    while i < n-1:\n        if a[i] == a[i+1]:\n            b.append(a[i])\n            i += 1\n            \n        i += 1\n        \n    p2s = lambda x, y : (x+y)**2/(x*y)\n    \n    for i in range(len(b)-1):\n        if p2s(res_a, res_b) > p2s(b[i], b[i+1]):\n            res_a, res_b = b[i], b[i+1]\n            \n    print(res_a, res_a, res_b, res_b)\n    \n"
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
