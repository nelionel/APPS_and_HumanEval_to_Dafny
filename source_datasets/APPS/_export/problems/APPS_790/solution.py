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
        _SRC = "n, k = list(map(int, input().split()))\na = list(map(int, input().split()))\nd = list(map(int, input().split()))\n\nif k == 0:\n    best = 0\n    curr = sum(a)\n    for i in range(n):\n        best = max(best, curr - d[i])\n        curr -= a[i]\n    print(best)\nelif k == 1:\n    best = sum(a[:-1]) - min(d[:-1])\n    \n    other = sum(a)\n    other -= sorted(d)[0]\n    other -= sorted(d)[1]\n\n    curr = sum(a)\n    for i in range(n):\n        if i:\n            best = max(best, curr - d[i])\n        curr -= a[i]\n\n    o2 = sum(a) - min(a[1:]) - d[0]\n    \n    print(max((best,other,0, o2)))\nelse:\n    print(max((sum(a) - min(d[:-1]),0,a[-1] - d[-1])))\n"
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
