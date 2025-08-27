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
        _SRC = "n, m = list(map(int, input().split()))\na = [-1] * m\nb = []\nf = True\nfor i in range(n):\n    s = input()\n    q = set()\n    for j in range(len(s)):\n        if (s[j] == \"#\"):\n            q.add(j)\n    for j in range(len(s)):\n        if (s[j] == \"#\"):\n            if (a[j] == -1):\n                a[j] = i\n            else:\n                if b[a[j]] != q:\n                    f = False\n    b.append(q)\n    #print(a, b, f)\nif f:\n    print(\"Yes\")\nelse:\n    print(\"No\")\n"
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
