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
        _SRC = "n, a, b = list(map(int, input().split()))\ns = input()\ns += '*'\nn += 1\nm = []\ni = 0\ni1 = -1\nwhile i < len(s):\n    if s[i] == '*':\n        if i - i1 > 1:\n            m.append(i - i1 - 1)\n        i1 = i\n    i += 1\nsm = a + b\nfor c in m:\n    if c % 2 == 0:\n        a = max(0, a - c // 2)\n        b = max(0, b - c // 2)\n    else:\n        if a > b:\n            a = max(0, a - (c + 1) // 2)\n            b = max(0, b - c // 2)\n        else:\n            b = max(0, b - (c + 1) // 2)\n            a = max(0, a - c // 2)\nprint(sm - a - b)\n"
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
