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
        _SRC = "from bisect import bisect_left\n\n\nN, M = list(map(int, input().split()))\nS = input()\ngood = []\nbad = []\nfor i in range(N + 1):\n    if S[i] == \"1\":\n        bad.append(i)\n    else:\n        good.append(i)\n\nans = []\ncur = N\nwhile True:\n    if cur == 0:\n        print((\" \".join(map(str, ans[::-1]))))\n        break\n    idx = bisect_left(good, cur - M)\n    nx = good[idx]\n    ans.append(cur - nx)\n    if cur == nx:\n        print((-1))\n        break\n    cur = nx\n"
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
