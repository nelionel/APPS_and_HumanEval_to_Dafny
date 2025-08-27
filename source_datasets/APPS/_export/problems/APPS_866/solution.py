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
        _SRC = "from functools import reduce\n\nx,y=list(map(int,input().split()))\nmod = 10 ** 9 + 7\n\nif (2 * y - x) % 3 != 0 or (2 * x - y) % 3 != 0:\n  print(\"0\")\n  return\n  \na,b = (2 * y - x) // 3, (2 * x - y) // 3 \n\nr = min(a,b)\n\nif r == 0:\n  print(\"1\")\nelif r < 0:\n  print(\"0\")\nelse:\n  numerator = reduce(lambda x, y: x * y % mod, range(a + b - r + 1, a + b + 1))\n  denominator = reduce(lambda x, y: x * y % mod, range(1,r + 1))\n  print(numerator * pow(denominator, mod - 2, mod) % mod)"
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
