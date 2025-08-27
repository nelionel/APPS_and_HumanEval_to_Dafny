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
        _SRC = "n = int(input())\nl = [int(x) for x in input().split()]\nc = [int(x) for x in input().split()]\n\n\ndef gcd(a, b):\n    if b == 0:\n        return a\n    else:\n        return gcd(b, a % b)\n\ngcds = {0: 0}\n\nfor i in range(n):\n    adds = {}\n    for g in list(gcds.keys()):\n        x = gcd(g, l[i])\n        y = gcds.get(x)\n        u = gcds[g]\n        if y is not None:\n            if u + c[i] < y:\n                t = adds.get(x)\n                if t and t > u + c[i] or t is None:\n                    adds[x] = u + c[i]\n        else:\n            t = adds.get(x)\n            if t and t > u + c[i]or t is None:\n                adds[x] = u + c[i]\n    gcds.update(adds)\n\nif gcds.get(1):\n    print(gcds[1])\nelse:\n    print(-1)\n\n"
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
