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
        _SRC = "mod = 10**9 + 7\n\ndef power(p, e):\n  ret = 1\n  while(e):\n    if(e & 1):\n      ret *= p\n      ret %= mod\n    p *= p\n    e >>= 1\n  return ret\n\nN = int(input())\nC = list(map(int, input().split()))\nC.sort()\n\nf = 0\nfor i in range(N):\n  f += (N - i + 1) * C[i]\n  f %= mod\n\nf *= power(2, N - 1)**2 % mod\nf %= mod\nprint(f)"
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
