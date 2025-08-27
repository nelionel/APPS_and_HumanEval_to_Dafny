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
        _SRC = "tests = int(input())\nINF = 10**20\n\nfor test in range(tests):\n    n, w = map(int, input().split())\n    res = INF\n    for k in range(17):\n        for d in range(10):\n            tmp = 0\n            for i in range(w+1):\n                if d+i <= 9:\n                    tmp += 9*k+d+i\n                else:\n                    tmp += 1+(d+i)-10\n            if n >= tmp and (n-tmp)%(w+1) == 0:\n                s = (n-tmp)//(w+1)\n                if s <= 8:\n                    prefix = str(s)\n                else:\n                    prefix = str((s-8)%9)+\"9\"*((s-8)//9)+\"8\"\n                prefix += \"9\"*k\n                prefix += str(d)\n                x = int(prefix)\n                if sum(sum(int(c) for c in str(x+i)) for i in range(w+1)) == n:\n                    res = min(res, x)\n    if res == INF: res = -1\n    print(res)"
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
