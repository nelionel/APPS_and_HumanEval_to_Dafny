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
        _SRC = "n = int(input())\na = [int(i) for i in input().split()]\n\ndef isp2(x):\n\treturn (x >= 1) and ((x & (x - 1)) == 0)\n\np2 = [2 ** i for i in range(33)]\n\nd = {}\nfor i in a:\n\tif i in d:\n\t\td[i] += 1\n\telse:\n\t\td[i] = 1\n\nk = 0\nfor i in d:\n\tfor p in p2:\n\t\tj = p - i\n\t\tif j > i:\n\t\t\tbreak;\n\t\tif j in d:\n\t\t\tif i == j:\n\t\t\t\tk += d[i] * (d[i] - 1) // 2\n\t\t\telse:\n\t\t\t\tk += d[i] * d[j]\n\nprint(k)\n"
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
