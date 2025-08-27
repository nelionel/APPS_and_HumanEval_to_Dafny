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
        _SRC = "n = int(input())\nd = []\nfor i in range(n):\n    d.append(input())\n\nfor i in range(n):\n    if d[i].count('E') == n:\n        break\nelse:\n    for i in range(n):\n        print(i+1, d[i].index('.')+1)\n    return\n\nfor i in range(n):\n    res = 0\n    for j in range(n):\n        if d[j][i] == 'E':\n            res += 1\n    if res == n:\n        break\nelse:\n    for i in range(n):\n        for j in range(n):\n            if d[j][i] == '.':\n                print(j+1, i+1)\n                break\n    return\nprint(-1)"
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
