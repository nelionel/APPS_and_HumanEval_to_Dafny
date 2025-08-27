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
        _SRC = "n, x = input().split()\nn, x = int(n), int(x)\n\nm1 = 2 ** 17\nm2 = 2 ** 18\n\nif n == 2 and x == 0:\n    print(\"NO\")\nelif n == 1:\n    a = [x]\nelif n == 2 and x > 0:\n    a = [0, x]\nelse:\n    a = []\n    ans = 0\n    for i in range(1, n-2):\n        ans ^= i\n        a.append(i)\n    if ans == x:\n        a.append(m1)\n        a.append(m2)\n        a.append(m1+m2)\n    else:\n        a.append(m1)\n        a.append(m1 ^ x ^ ans)\n        a.append(0)\nif not (n == 2 and x == 0):\n    print(\"YES\")\n    print(\" \".join([str(e) for e in a]))\n"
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
