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
        _SRC = "def main():\n    n = int(input())\n    l = list(map(int, input().split()))\n    seive = [False, True] * max(l)\n    a = len(seive)\n    for i in range(3, int(a ** .5) + 1, 2):\n        if seive[i]:\n            for j in range(i * i, a, i):\n                seive[j] = False\n    i = l.count(1)\n    if i:\n        res = [1] * i\n        for a in l:\n            if a > 1 and seive[a + 1]:\n                res.append(a)\n                break\n        if len(res) > 1:\n            print(len(res))\n            print(*res)\n            return\n    l0, l1 = [], []\n    for a in l:\n        if a != 1:\n            if a & 1:\n                for b in l0:\n                    if seive[a + b]:\n                        print(2)\n                        print(a, b)\n                        return\n                l1.append(a)\n            else:\n                for b in l1:\n                    if seive[a + b]:\n                        print(2)\n                        print(a, b)\n                        return\n                l0.append(a)\n    print(1)\n    print(l[0])\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
