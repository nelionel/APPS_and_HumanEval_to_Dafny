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
        _SRC = "import sys\n\nn, k = list(map(int, input().split(' ')))\n\ns = input()\n\ndef max_streak(s):\n    result = 0\n\n    for i in range(len(s)):\n        j = i\n        while j < len(s) and s[j] == 'N':\n            j += 1\n\n        result = max(result, j - i)\n\n    return result\n\nfor i in range(n - k + 1):\n    cur = list(s)\n    for j in range(i, i + k):\n        if cur[j] == '?':\n            cur[j] = 'N'\n\n    for j in range(i):\n        if cur[j] == '?':\n            cur[j] = 'Y'\n\n    for j in range(i + k, n):\n        if cur[j] == '?':\n            cur[j] = 'Y'\n\n    if max_streak(cur) == k:\n        print('YES')\n        return\n\nprint('NO')\n"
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
