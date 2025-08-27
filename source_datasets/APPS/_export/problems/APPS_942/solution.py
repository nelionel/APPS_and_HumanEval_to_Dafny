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
        _SRC = "input()\nl = list(map(int, input().split()))\nd = {}\nd2 = {}\nans = []\nn = 1\nfor i in l:\n    i = len(l) - i\n    if i not in d:\n        d[i] = n\n        n += 1\n    if i not in d2:\n        d2[i] = 0\n    if d2[i] >= i:\n        d[i] = n\n        d2[i] = 0\n        n += 1\n    ans.append(d[i])\n    d2[i] += 1\nnums = {}\ntot = 0\nfor i in ans:\n    tot += 1\n    if i not in nums:\n        nums[i] = 0\n    nums[i] += 1\nfor i in range(len(ans)):\n    if tot - nums[ans[i]] != l[i]:\n        print(\"Impossible\")\n        return\nprint(\"Possible\")\nprint(\" \".join(map(str, ans)))\n\n"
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
