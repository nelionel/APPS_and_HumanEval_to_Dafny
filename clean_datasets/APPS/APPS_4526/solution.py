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
        _SRC = "for _ in range(int(input())):\n    n = int(input())\n    ar = list(map(int, input().split()))\n    keke = dict()\n    for elem in ar:\n        if elem in keke:\n            keke[elem] += 1\n        else:\n            keke[elem] = 1\n    ans = 0\n    for i in range(n):\n        num = ar[i]\n        for j in range(i + 1, n):\n            num += ar[j]\n            if num in keke:\n                ans += keke[num]\n                keke[num] = 0\n    print(ans)"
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
