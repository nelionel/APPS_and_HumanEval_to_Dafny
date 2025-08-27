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
        _SRC = "n = int(input())\n\na = list(map(int, input().split()))\nb = list(map(int, input().split()))\n\ndef f(l):\n    s = sum(l)\n    sume = [s for i in range(n)]\n    s3 = [0 for i in range(n)]\n    ts = 0\n    for i in range(1, n):\n        sume[i] = sume[i - 1] - l[i - 1]\n        ts += i * l[i]\n        s3[n - i - 1] = s3[n - i] + i * l[n - i - 1]\n    s2 = [ts for i in range(n)]\n    for i in range(1, n):\n        s2[i] = s2[i - 1] - (i - 1) * l[i - 1]\n    return sume, s2, s3\n\na1, a2, a3 = f(a)\nb1, b2, b3 = f(b)\n\nbest = 0\ncurr, t = 0, 0\nfor i in range(n):\n    if i % 2 == 0:\n        pot = curr + t * a1[i] + a2[i] - i * a1[i] +\\\n                (t + n - i) * b1[i] + b3[i]\n    else:\n        pot = curr + t * b1[i] + b2[i] - i * b1[i] +\\\n                (t + n - i) * a1[i] + a3[i]\n    best = max(best, pot)\n    if i % 2 == 0:\n        curr += t * a[i] + (t + 1) * b[i]\n    else:\n        curr += t * b[i] + (t + 1) * a[i]\n    t += 2\nprint(max(best, curr))\n"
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
