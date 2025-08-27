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
        _SRC = "mod = 998244353\n\nn = int(input())\n\na = list(map(int, input().split()))\n\nd = {}\n\nfor i in range(n):\n\tif a[i] not in d:\n\t\td[a[i]] = (i, i)\n\telse:\n\t\td[a[i]] = (d[a[i]][0], i)\n\nd2 = {}\n\nfor k, v in list(d.items()):\n\tif v[0] != v[1]:\n\t\td2[k] = v\n\nactive, ans = 0, 1\n\nfor i in range(n - 1):\n\tif a[i] in d2:\n\t\tif i == d2[a[i]][0]:\n\t\t\tactive += 1\n\t\tif i == d2[a[i]][1]:\n\t\t\tactive -= 1\n\tif active == 0:\n\t\tans = (ans * 2) % mod\n\nprint(ans)\n"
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
