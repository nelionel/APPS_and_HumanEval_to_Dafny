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
        _SRC = "n = int(input())\nB = list(map(int, input().split()))\nA = []\nfor i in range(100):\n    A.append([])\nfor i in B:\n    x = i\n    c = 0\n    while x % 2 == 0:\n        x //= 2\n        c += 1\n    A[c].append(i)\nmlen = 0\nf = 1\nfor lst in A:\n    mlen = max(mlen, len(lst))\nans = []\nfor lst in A:\n    if len(lst) == mlen and f:\n        f = 0\n    else:\n        for x in lst:\n            ans.append(x)\nprint(len(ans))\nprint(' '.join(list(map(str, ans))))\n"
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
