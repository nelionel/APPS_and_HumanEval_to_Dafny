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
        _SRC = "t = int(input())\nfor _ in range(t):\n    n = int(input())\n    a = list(map(int, input().split()))\n    b = list(map(int, input().split()))\n\n    works = True\n    if n % 2:\n        if a[n//2] != b[n//2]:\n            works = False\n\n    pairsA = []\n    for i in range(n//2):\n        f = a[i]\n        s = a[n - i - 1]\n        if f > s:\n            f, s = s, f\n        pairsA.append((f,s))\n\n    pairsB = []\n    for i in range(n//2):\n        f = b[i]\n        s = b[n - i - 1]\n        if f > s:\n            f, s = s, f\n        pairsB.append((f,s))\n\n    pairsA.sort()\n    pairsB.sort()\n\n    if works and pairsA == pairsB:\n        print('Yes')\n    else:\n        print('No')\n"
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
