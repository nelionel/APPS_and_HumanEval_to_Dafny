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
        _SRC = "def det(s, i, j):\n    ans = 0\n    curr = i\n    for a in s:\n        if a == curr:\n            ans += 1\n            if curr == i: curr = j\n            else: curr = i\n\n    if i == j: return ans\n    return ans // 2 * 2\n\nfor t in range(int(input())):\n    s = list(map(int, list(input())))\n    ans = 0\n    \n    for i in range(10):\n        for j in range(10):\n            ans = max(ans, det(s, i, j))\n\n    print(len(s)-ans)\n"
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
