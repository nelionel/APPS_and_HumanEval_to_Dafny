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
        _SRC = "from math import *\n\nn, q = list(map(int, input().split()))\nafter = min(15, n)\nbefore = n - after\n\n\ndef calc(left, right):\n    return right * (right + 1) // 2 - left * (left - 1) // 2\n\n\ndef perm(i):\n    unused = [i + 1 for i in range(after)]\n    arr = []\n    for j in reversed(list(range(after))):\n        cur = i // factorial(j)\n        arr.append(unused[cur])\n        del unused[cur]\n        i -= cur * factorial(j)\n    return arr\n\n\np = perm(0)\nx = 0\n\nfor _ in range(q):\n    line = list(map(int, input().split()))\n\n    if len(line) == 3:\n        # type 1\n        l = line[1]\n        r = line[2]\n        res = 0\n        if l <= before:\n            if r <= before:\n                res += r * (r + 1) // 2\n            else:\n                res += before * (before + 1) // 2\n            res -= l * (l - 1) // 2\n            l = before + 1\n        if r > before:\n            res += sum(p[l-1-before:r-before]) + (r-l+1) * before\n\n        print(res)\n    else:\n        # type 2\n        x += line[1]\n        p = perm(x)\n"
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
