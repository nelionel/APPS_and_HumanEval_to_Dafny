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
        _SRC = "n = int(input())\na = list(map(int, list(input())))\nfor i in range(n - 1):\n    sm = sum(a[:i + 1])\n    tn = 0\n    res = True\n    has = False\n    for j in range(i + 1, n):\n        tn += a[j]\n        if (tn == sm):\n            tn = 0\n            has = True\n        elif tn > sm:\n            res = False\n            break\n    if (tn == 0 and res and has):\n        print(\"YES\")\n        break\nelse:\n    print(\"NO\")"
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
