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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\n\nm = int(input())\nb = list(map(int, input().split()))\n\nptra = 1\nptrb = 1\nsa = a[0] \nsb = b[0]\nans = 0\n\nwhile ptra != n and ptrb != m:\n    if sa == sb:\n        ans += 1\n        sa = a[ptra]\n        sb = b[ptrb]\n        ptra += 1\n        ptrb += 1\n        continue\n    if sa < sb:\n        sa += a[ptra]\n        ptra += 1\n    else:\n        sb += b[ptrb]\n        ptrb += 1\nwhile ptra != n:\n    sa += a[ptra]\n    ptra += 1\nwhile ptrb != m:\n    sb += b[ptrb]\n    ptrb += 1\nif sa != sb:\n    print(-1)\n    return\nprint(ans + 1)\n\n"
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
