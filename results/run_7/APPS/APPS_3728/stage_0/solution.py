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
        _SRC = "import sys\n\nn, m = list(map(int,input().split()))\ng = [list(map(int,input().split())) for _ in range(n)]\nfor c1 in range(m):\n    for c2 in range(c1, m):\n        ok = True\n        for row in g:\n            row[c1], row[c2] = row[c2], row[c1]\n            cnt = 0\n            for i in range(m):\n                if row[i] != i + 1:\n                    cnt += 1\n                if cnt > 2:\n                    break\n            row[c1], row[c2] = row[c2], row[c1]\n            if cnt > 2:\n                ok = False\n                break\n        if ok:\n            print('YES')\n            return\nprint('NO')\n"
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
