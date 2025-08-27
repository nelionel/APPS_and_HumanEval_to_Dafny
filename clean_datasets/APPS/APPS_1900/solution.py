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
        _SRC = "def main():\n    _, k, m = [int(x) for x in input().split()]\n    a = []\n    last = (\"-1\", 0)\n    a.append(last)\n    for ai in input().split():\n        if last[0] == ai:\n            last = (ai, last[1]+1)\n            a[-1] = last\n        else:\n            last = (ai, 1)\n            a.append(last)\n\n        if last[1] == k:\n            a.pop()\n            last = a[-1]\n    a.pop(0)\n\n    s1 = 0\n    while len(a) > 0 and a[0][0] == a[-1][0]:\n        if len(a) == 1:\n            s = a[0][1] * m\n            r1 = s % k\n            if r1 == 0:\n                print(s1 % k)\n            else:\n                print(r1 + s1)\n            return\n        join = a[0][1] + a[-1][1]\n\n        if join < k:\n            break\n        elif join % k == 0:\n            s1 += join\n            a.pop()\n            a.pop(0)\n        else:\n            s1 += (join // k) * k\n            a[0] = (a[0][0], join % k)\n            a.pop()\n            break\n\n    s = 0\n    for ai in a:\n        s += ai[1]\n\n    print(s*m + s1)\n\n\ndef __starting_point():\n    main()\n__starting_point()"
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
