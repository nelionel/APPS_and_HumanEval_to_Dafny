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
        _SRC = "def ii():\n    return int(input())\ndef mi():\n    return list(map(int, input().split()))\ndef li():\n    return list(mi())\n\n# B. The Fair Nut and Strings\n\nn, k = mi()\ns = input().strip()\nt = input().strip()\n\nans = 0\njj = 0\nfor i in range(n):\n    if s[i] == t[i]:\n        ans += 1\n        jj = i + 1\n    else:\n        break\ncur = 2\nfor j in range(jj, n):\n    if s[j] == 'b':\n        cur -= 1\n    if t[j] == 'a':\n        cur -= 1\n    if cur >= k:\n        ans += k * (n - j)\n        break\n    ans += cur\n    cur *= 2\n\nprint(ans)\n"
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
