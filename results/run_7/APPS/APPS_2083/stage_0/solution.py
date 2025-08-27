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
        _SRC = "def main():\n    s = input().split()\n    n,T,c = int(s[0]), int(s[1]), float(s[2])\n    a = list(map(int, input().split()))\n    m = int(input())\n    q = list(map(int, input().split()))\n    sumA, approx, mean = [0], [],  0.\n    for i in range(1, n+1):\n        mean = (mean+a[i-1]/T)/c\n        approx.append(mean)\n        sumA.append(a[i-1] + sumA[i-1])\n    ans = [(sumA[q[i]]-sumA[q[i]-T])/T for i in range(m)]\n    for i in range(m):\n        print('%.6f' % ans[i], '%.6f' % approx[q[i]-1], '%.6f' % (abs(approx[q[i]-1]- ans[i])/ans[i]))        \ndef __starting_point():\n    main()\n\n__starting_point()"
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
