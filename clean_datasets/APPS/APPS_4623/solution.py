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
        _SRC = "for _ in range(int(input())):\n    n = int(input())\n    wt = list(map(int, input().split()))\n    count = {}\n    for x in wt:\n        if x not in count:\n            count[x] = 0\n        count[x] += 1\n    k = 0\n\n    for s in range(101):\n        temp = 0\n        temp2 = 0\n        for x in count:\n            if (s - x) in count:\n                if (s - x) == x:\n                    temp2 += count[x] // 2\n                else:\n                    temp += min(count[x], count[s -x])\n        \n        k = max(k, temp//2 + temp2)\n    print(k)\n"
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
