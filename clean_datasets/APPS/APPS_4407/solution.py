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
        _SRC = "from collections import Counter\n\nn, q = map(int, input().split())\na = map(int, input().split())\nb = [int(input()) for _ in range(q)]\n\ncounts = 32 * [0]\n\nfor value, count in Counter(a).items():\n    counts[value.bit_length() - 1] = count\n\nfor bj in b:\n    ans = 0\n    \n    for i in reversed(range(32)):\n        count = min(bj >> i, counts[i])\n        ans += count\n        bj -= count << i\n    \n    if bj != 0:\n        print(-1)\n    else:\n        print(ans)"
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
