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
        _SRC = "n, k = map(int, input().split())\narr = [int(i) for i in input().split()]\narr2 = []\nfor i in range(n):\n    arr2.append((arr[i], i))\narr2.sort()\nans = []\nfor i in arr2:\n    if k >= i[0]:\n        k -= i[0]\n        ans.append(i[1])\nprint(len(ans))\nfor i in ans:\n    print(i + 1, end = ' ')"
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
