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
        _SRC = "n,m,k = list(map(int, input().strip().split()))\na = list(map(int, input().strip().split()))\na.sort()\n\ncount = 0\n\nstart = 0\nkonec = 0\nur = 0\nwhile start < len(a):\n    if a[start] is not None:\n        v = a[start]\n        while konec < len(a) and a[konec] - v < m :\n            ur += 1\n            if ur >= k:\n                #print(a,start,konec,ur)\n                a[konec] = None\n                count += 1\n                ur -= 1\n            konec += 1\n    if a[start] is not None:\n        ur -= 1\n    start += 1\n\nprint(count)\n            \n            \n    \n    \n"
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
