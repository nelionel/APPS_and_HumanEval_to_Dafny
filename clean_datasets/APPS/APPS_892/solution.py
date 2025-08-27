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
        _SRC = "def main():\n    from collections import Counter\n    n, m = list(map(int, input().split()))\n    l = list(map(int, input().split()))\n    m += 1\n    tmp = Counter(x for x in l if 1 < x < m)\n    num = [0] * m\n    for x, v in list(tmp.items()):\n        for i in range(x, m, x):\n            num[i] += v\n    lcm = max(list(range(m)), key=num.__getitem__)\n    if lcm:\n        tmp = {x for x in list(tmp.keys()) if not lcm % x}\n        tmp.add(1)\n        res = [i for i, x in enumerate(l, 1) if x in tmp]\n    else:\n        res, lcm = [i for i, x in enumerate(l, 1) if x == 1], 1\n    print(lcm, len(res))\n    if res:\n        print(' '.join(map(str, res)))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
