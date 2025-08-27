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
        _SRC = "def gen(a, b):\n    gener = ''\n    for i in range(k):\n        if a[i] == b[i]:\n            gener += a[i]\n        else:\n            if 'S' not in (a[i], b[i]):\n                gener += 'S'\n            elif 'E' not in (a[i], b[i]):\n                gener += 'E'\n            else:\n                gener += 'T'\n    return gener\n\n\nn, k = list(map(int, input().split()))\ncards = []\ndiff = set()\nfor i in range(n):\n    s = input()\n    cards.append(s)\n    diff.add(s)\nans = 0\nwas = set()\nfor i in range(n):\n    for j in range(i + 1, n):\n        aaa = gen(cards[i], cards[j])\n        if aaa in diff and max(cards[i], cards[j], aaa) + min(cards[i], cards[j], aaa) not in was:\n            ans += 1\n            was.add(max(cards[i], cards[j], aaa) + min(cards[i], cards[j], aaa))\nprint(ans)\n"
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
