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
        _SRC = "n, m = map(int, input().split())\na = list(map(int, input().split()))\nb = list(map(int, input().split()))\nt1, t2 = 0, 0\nfor i in a:\n    t1 ^= i\nfor i in b:\n    t2 ^= i\nif t1 != t2:\n    print('NO')\nelse:\n    print('YES')\n    for i in range(n-1):\n        for j in range(m-1):\n            print(0, end=' ')\n        print(a[i])\n    tmp = 0\n    for j in range(m-1):\n        print(b[j], end=' ')\n        tmp ^= b[j]\n    print(a[n-1]^tmp)\n"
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
