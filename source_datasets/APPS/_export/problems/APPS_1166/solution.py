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
        _SRC = "import sys\n\n\ndef __starting_point():\n    cin = sys.stdin\n\n    n = int(next(cin))\n    a = list(map(int, next(cin).split()))\n\n    n2idx = {a[i]: i for i in range(n)}\n\n    f = [False] * (n+1)\n\n    for i in range(n, 0, -1):\n        idx_lg = n2idx[i]\n\n        win_flag = False\n        for j in range(idx_lg%i, n, i):\n            if a[j] > i and not f[a[j]]:\n                win_flag = True\n                break\n        f[i] = win_flag\n        \n    f = ''.join(['A' if f[a_i] else 'B' for a_i in a])\n    print(f, flush=True)\n\n__starting_point()"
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
