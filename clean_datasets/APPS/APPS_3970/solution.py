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
        _SRC = "n, k = map(int, input().split())\nt = list(map(int, input().split()))\nif k == 1: print(len(set(t)))\nelse:\n    p = [set() for i in range(30)]\n    for i in t:\n        j = 0\n        while i % k == 0:\n            i //= k\n            j += 1\n        p[j].add(i)\n    for j in range(1, 30):\n        p[j] -= p[j - 1]\n    print(sum(len(i) for i in p))"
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
