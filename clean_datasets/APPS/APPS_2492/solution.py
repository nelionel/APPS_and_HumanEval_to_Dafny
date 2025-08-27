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
        _SRC = "import numpy as np\nn,k = map(int,input().split())\na = np.array(list(map(int,input().split())))\na.sort()\nposi = a[a>0]\nzero = a[a==0]\nnega = a[a<0]\n\ndef cnt(x):\n    c = 0\n    if x >= 0:\n        c += len(zero)*n\n    c += np.searchsorted(a, x // posi, side = 'right').sum()\n    c += (n-np.searchsorted(a, (- x - 1) // (-nega), side = 'right')).sum()\n    c -= np.count_nonzero(a * a <= x)\n    return c // 2\n\nl = - 10 ** 18\nr = 10 ** 18\nwhile l + 1 < r:\n    m = (l + r) // 2\n    if cnt(m) < k:\n        l = m\n    else:\n        r = m\nprint(r)"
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
