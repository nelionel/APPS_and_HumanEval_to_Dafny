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
        _SRC = "s = input()\nt = input()\noverlap = t\ntt = ''\nfor i in range(len(t) - 1):\n    tt = tt + t[i]\n    if (t.endswith(tt)):\n        overlap = t[i + 1:]\nzro = s.count('0')\nmek = s.count('1')\nzro_tum = t.count('0')\nmek_tum = t.count('1')\nzro_toxum = overlap.count('0')\nmek_toxum = overlap.count('1')\n\nif (zro >= zro_tum and mek >= mek_tum):\n    print(t, end='')\n    zro -= zro_tum\n    mek -= mek_tum\nif zro_toxum:\n    k = zro//zro_toxum\nelse:\n    k = 10000000000\nif mek_toxum:\n    n = mek//mek_toxum\nelse:\n    n = 10000000000\nans = min(n, k)\nprint(overlap * ans, end='')\nzro -= zro_toxum * ans\nmek -= mek_toxum * ans\nprint('0' * zro + '1' * mek)"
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
