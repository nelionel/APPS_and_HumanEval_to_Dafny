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
        _SRC = "def main():\n    s = input()\n    a = b = c = 0\n    for elem in s:\n        if elem == \"B\":\n            a += 1\n        elif elem == \"S\":\n            b += 1\n        else:\n            c += 1\n    na, nb, nc = map(int, input().split())\n    pa, pb, pc = map(int, input().split())\n    k = int(input())\n\n    l = 0\n    r = 10**13\n    while r - l > 1:\n        m = (l + r) // 2\n        cntA = max(0, a * m - na)\n        cntB = max(0, b * m - nb)\n        cntC = max(0, c * m - nc)\n        money = cntA * pa + cntB * pb + cntC * pc\n        if money <= k:\n            l = m\n        else:\n            r = m\n    print(l)\n\nmain()"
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
