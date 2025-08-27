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
        _SRC = "def main():\n    w, h, n = list(map(int, input().split()))\n    res, vrt, hor = [], [], []\n    vh = (vrt, hor)\n    for i in range(n):\n        s = input()\n        x = int(s[2:])\n        flag = s[0] == 'V'\n        vh[flag].append(i)\n        res.append([x, flag])\n    dim = []\n    for tmp, m in zip(vh, (h, w)):\n        tmp.sort(key=lambda e: res[e][0])\n        u = [None, [0]]\n        dim.append(u)\n        j = z = 0\n        for i in tmp:\n            x = res[i][0]\n            if z < x - j:\n                z = x - j\n            j = x\n            v = [u, res[i]]\n            u.append(v)\n            u = v\n            res[i].append(u)\n        v = [u, [m], None]\n        u.append(v)\n        dim.append(v)\n        if z < m - j:\n            z = m - j\n        dim.append(z)\n    l, r, wmax, u, d, hmax = dim\n    whmax = [wmax, hmax]\n    for i in range(n - 1, -1, -1):\n        x, flag, link = res[i]\n        u = whmax[flag]\n        res[i] = u * whmax[not flag]\n        link[0][2] = link[2]\n        link[2][0] = link[0]\n        v = link[2][1][0] - link[0][1][0]\n        if u < v:\n            whmax[flag] = v\n    print('\\n'.join(map(str, res)))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
