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
        _SRC = "import numpy as np\n\nk, q = map(int, input().split())\nd = np.array(list(map(int, input().split())))\n\nfor i in range(q):\n  n, x, m = map(int, input().split())\n  mod_d = d % m\n  modsum_d = mod_d.cumsum()\n  _q, _m = divmod(n - 1, k)\n  \n  ans = modsum_d[k - 1] * _q\n  if _m > 0:\n    ans += modsum_d[_m - 1]\n  ans = n - 1 - (ans + x % m) // m - np.count_nonzero(mod_d == 0) * _q\n  if _m > 0:\n    ans -= np.count_nonzero(mod_d[0 : _m] == 0)\n  print(ans)"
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
