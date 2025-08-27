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
        _SRC = "t = int(input())\ndef gcd(x, y):\n    while y:\n        x, y = y, x % y\n    return x\n\nfor i in range(t):\n    a, b, q = map(int, input().split())\n    z = gcd(a, b)\n    target = (a * b)//z\n    pref = [0]\n    for j in range(1, target + 1):\n        if (j%a)%b != (j%b)%a:\n            pref.append(pref[-1]+1)\n        else:\n            pref.append(pref[-1])\n    \n    result = []\n    for i in range(q):\n        l , r = map(int, input().split())\n        temp_r = (r//target) * pref[-1]\n        r = r%target\n        l -= 1\n        temp_l = (l//target) * pref[-1]\n        l = l%target\n        temp_r += pref[r]\n        temp_l += pref[l]\n        result.append(temp_r - temp_l)\n    print(*result)"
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
