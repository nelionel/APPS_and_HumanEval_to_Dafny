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
        _SRC = "n , k = input().split()\n\nn , k = int(n), int(k)\n\nd = {}\n\narr = list(map(int, input().split()))\nfor i in arr:\n    if i in d:\n        d[i] += 1\n    else:\n        d[i] = 1;\n\narr = list(set(arr))\narr.sort()\n\ncnt = 0\nfor i in range(len(arr)-1):\n    if (arr[i] + k >= arr[i+1]):\n        cnt += d[arr[i]]\n\nprint(n - cnt)\n"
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
