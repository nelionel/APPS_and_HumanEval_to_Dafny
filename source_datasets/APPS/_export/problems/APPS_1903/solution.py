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
        _SRC = "n, m, d = list(map(int, input().split()))\n\na = []\nb = []\n\nfor i in range(n):\n    a.append(list(map(int, input().split())))\n\nfor i in range(m):\n    b.append(list(map(int, input().split())))\n\na = sorted(a, key=lambda x: x[0] + (1- x[1] * 1e-10))\nb = sorted(b, key=lambda x: x[0] + (1- x[1] * 1e-10))\n\ntc, td = 0, 0\n\ntc += a[-1][0]\ntc += b[-1][0]\ntd += a[-1][1]\ntd += b[-1][1]\n\nai = n - 1\nbi = m - 1\n\nif td > d:\n    print(0)\n    return\n\nwhile ai > 0:\n    t = ai - 1\n    if td + a[t][1] <= d:\n        td += a[t][1]\n        tc += a[t][0]\n        ai -= 1\n        continue\n    else:\n        break\n    \ncmax = tc\n\nwhile bi > 0:\n    bi -= 1\n    tc += b[bi][0]\n    td += b[bi][1]\n    \n    while td > d and ai < n:\n        tc -= a[ai][0]\n        td -= a[ai][1]\n        ai += 1\n    \n    if ai == n:\n        break\n    \n    if td <= d:\n        cmax = max(cmax, tc)\n        \nprint(cmax)"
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
