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
        _SRC = "import sys\n\nq = int(sys.stdin.readline().strip())\nfor Q in range(0, q):\n    s = sys.stdin.readline().strip()\n    t = sys.stdin.readline().strip()\n    p = sys.stdin.readline().strip()\n    i = 0\n    j = 0\n    alpha = [0] * 26\n    while i != len(s) and j != len(t):\n        if s[i] == t[j]:\n            i = i + 1\n            j = j + 1\n        else:\n            k = ord(t[j]) - ord('a')\n            j = j + 1\n            alpha[k] = alpha[k] + 1\n    if i != len(s):\n        print(\"NO\")\n    else:\n        while j < len(t):\n            k = ord(t[j]) - ord('a')\n            j = j + 1\n            alpha[k] = alpha[k] + 1\n        j = 0\n        while j < len(p):\n            k = ord(p[j]) - ord('a')\n            j = j + 1\n            alpha[k] = alpha[k] - 1\n        if max(alpha) > 0:\n            print(\"NO\")\n        else:\n            print(\"YES\")"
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
