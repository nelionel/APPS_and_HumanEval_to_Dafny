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
        _SRC = "n, k = map(int, input().split())\narr = [0] * 26\ns = input()\naux = ord('A')\nfor i in range(len(s)):\n    arr[ord(s[i]) - aux] += 1\narr.sort(reverse = True)\ni = 0\nsum = 0\nwhile k > 0:\n    if arr[i] >= k:\n        sum += k ** 2\n        k = 0\n    else:\n        k -= arr[i]\n        sum += arr[i] ** 2\n        i += 1\nprint(sum)"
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
