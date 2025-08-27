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
        _SRC = "def solve(s, t, i, l):\n    if i == l:\n        return False\n    if s[i] == \"?\":\n        if solve(s, t, i + 1, l):\n            s[i] = t[i]\n            return True\n        elif t[i] == \"9\":\n            return False\n        s[i] = nxt[t[i]]\n        for j in range(i, l):\n            if s[j] == \"?\":\n                s[j] = \"0\"\n        return True\n    elif s[i] > t[i]:\n        for j in range(i, l):\n            if s[j] == \"?\":\n                s[j] = \"0\"\n        return True\n    elif s[i] < t[i]:\n        return False\n    else:\n        return solve(s, t, i + 1, l)\n\n\nn = int(input())\na = [list(input()) for _ in range(n)]\np = [\"0\"]\nnxt = {str(x): str(x + 1) for x in range(9)}\n\nfor i, ai in enumerate(a):\n    if len(p) > len(ai):\n        print(\"NO\")\n        break\n    if len(p) < len(ai):\n        if a[i][0] == \"?\":\n            a[i][0] = \"1\"\n        for j in range(len(ai)):\n            if a[i][j] == \"?\":\n                a[i][j] = \"0\"\n    elif not solve(a[i], p, 0, len(ai)):\n        print(\"NO\")\n        break\n    p = a[i]\nelse:\n    print(\"YES\")\n    print(\"\\n\".join(\"\".join(line) for line in a))"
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
