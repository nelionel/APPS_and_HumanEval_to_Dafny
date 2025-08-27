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
        _SRC = "import sys\nfin = sys.stdin\n\nn, k = map(int, fin.readline().split())\nc = list(map(int, fin.readline().split()))\ns = [0] * (n + 1)\nfor i in range(n):\n  s[i + 1] = s[i] + c[i]\n\nms = [i for i in range(n)]\nfor i in range(n - k - 1, k - 1, -1):\n  s_last = s[ms[i + 1] + k] - s[ms[i + 1]]\n  s_curr = s[i + k] - s[i]\n  if s_curr >= s_last:\n    ms[i] = i\n  else:\n    ms[i] = ms[i + 1]\n\na, b = 0, k\n\nfor i in range(n - 2 * k + 1):\n  j = i + k\n  sa = s[j] - s[i]\n  sb = s[ms[j] + k] - s[ms[j]]\n  if sa + sb > s[a + k] - s[a] + s[b + k] - s[b]:\n    a, b = i, ms[j]\n\nprint(a + 1, b + 1)"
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
