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
        _SRC = "#! /usr/bin/env python\n\nn = int(input())\ncounts = [0] * 5\nnums = [int(x) for x in input().split()]\nfor x in nums:\n    counts[x] += 1\n\ns = sum(nums)\nif s > 2 and s != 5:\n    ans = 0\n    if counts[1] >= counts[2]:\n        ans += counts[2]\n        counts[3] += counts[2]\n        counts[1] -= counts[2]\n        ans += 2 * (counts[1] // 3)\n        counts[3] += counts[1] // 3\n        counts[1] %= 3\n        if counts[3] > 0:\n            ans += counts[1]\n        elif counts[1] != 0:\n            ans += 2\n    else:\n        ans += counts[1]\n        counts[2] -= counts[1]\n        ans += 2 * (counts[2] // 3)\n        counts[2] %= 3\n        if counts[4] > 0:\n            ans += counts[2]\n        elif counts[2] != 0:\n            ans += 2\n    print(ans)\nelse:\n    print(-1)\n"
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
