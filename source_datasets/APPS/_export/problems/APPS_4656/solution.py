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
        _SRC = "t = int(input())\ndef gcd(a,b):\n    if b == 0:\n        return a\n    return gcd(b,a%b)\nfor _ in range(t):\n    n,k = map(int,input().split())\n    s = input()\n    occ = [0] * 26\n    for i in s:\n        occ[ord(i)-97] += 1\n    occ.sort()\n    occ.reverse()\n    for l in range(1,n+1):\n        cycle = gcd(l,k)\n        need = l//cycle\n        su = 0\n        for i in occ:\n            su += i//need\n        if su*need >= l:\n            wyn = l\n    print(wyn)"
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
