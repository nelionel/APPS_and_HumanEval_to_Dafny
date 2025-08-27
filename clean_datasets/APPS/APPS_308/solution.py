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
        _SRC = "x, y, n, c = 0, 0, 0, 0\ndef suma_impares(m):\n\treturn m * m\ndef suma_n(m):\n\treturn m * (m - 1) // 2\ndef cnt(t):\n\tu, d, l, r = x + t, x - t, y - t, y + t\n\tsuma = t ** 2 + (t + 1) ** 2\n\tif u > n: suma -= suma_impares(u - n)\n\tif d < 1: suma -= suma_impares(1 - d)\n\tif l < 1: suma -= suma_impares(1 - l)\n\tif r > n: suma -= suma_impares(r - n)\n\tif 1 - l > x - 1 and 1 - d > y - 1:\n\t\tsuma += suma_n(2 - l - x)\n\tif r - n > x - 1 and 1 - d > n - y:\n\t\tsuma += suma_n(r - n - x + 1)\n\tif 1 - l > n - x and u - n > y - 1:\n\t\tsuma += suma_n(1 - l - n + x)\n\tif u - n > n - y and r - n > n - x:\n\t\tsuma += suma_n(u - n - n + y)\n\treturn suma\n\t\nn, x, y, c = input().split()\nn, x, y, c = int(n), int(x), int(y), int(c)\n#for i in range(10):\n#\tprint(i, cnt(i))\nini, fin = 0, int(1e9)\ncont = int(1e9)\nwhile cont > 0:\n\tm = ini\n\tpaso = cont // 2\n\tm += paso\n\tif cnt(m) < c:\n\t\tini = m + 1\n\t\tcont -= paso + 1\n\telse:\n\t\tcont = paso\nprint(ini)"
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
