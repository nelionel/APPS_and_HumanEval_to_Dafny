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
        _SRC = "n1 = input()\nn = []\nfor i in n1:\n    n.append(int(i))\nk = len(n)\n\nfor i in range(k):\n    if (n[i] % 8) == 0:\n        print(\"YES\")\n        print(n[i])\n        return\n\nif k > 1:\n    for i in range(k):\n        t = n[i] * 10\n        for j in range(i+1, k):\n            if (t+n[j]) % 8 == 0:\n                print(\"YES\")\n                print(t+n[j])\n                return\nif k > 2:\n    for i in range(k):\n        t = n[i]*100\n        for j in range(i+1, k):\n            l = n[j]*10\n            for e in range(j+1, k):\n                #print(t, l, n[e])\n                if (t+l+n[e]) % 8 == 0:\n                    print(\"YES\")\n                    print(t+l+n[e])\n                    return\nprint(\"NO\")\n"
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
