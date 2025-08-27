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
        _SRC = "for _ in range(int(input())):\n    n, m = list(map(int, input().split()))\n    l = list(map(int, input().split()))\n    p = set(map(int, input().split()))\n    for i in range(len(l)):\n        for j in range(len(l) - 1):\n            if l[j] > l[j + 1] and j + 1 in p:\n                l[j], l[j + 1] = l[j + 1], l[j]\n    ans = True\n    for i in range(len(l) - 1):\n        if l[i] > l[i + 1]:\n            ans = False\n            break\n    print('YES' if ans else 'NO')\n"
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
