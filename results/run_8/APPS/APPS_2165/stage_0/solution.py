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
        _SRC = "# import getpass\nimport sys\nimport math\n\nEPS = 0.000000001\n\nfiles = True\ndebug = False\n\n# if getpass.getuser() == 'frohenk' and files:\n#     debug = True\n#     sys.stdin = open(\"test.in\")\n#     # sys.stdout = open('test.out', 'w')\n# elif files:\n#     # fname = \"gift\"\n#     # sys.stdin = open(\"%s.in\" % fname)\n#     # sys.stdout = open('%s.out' % fname, 'w')\n#     pass\n\n\ndef lcm(a, b):\n    return a * b // math.gcd(a, b)\n\n\ndef ria():\n    return [int(i) for i in input().split()]\n\n\ndef range_sum(a, b):\n    ass = (((b - a + 1) // 2) * (a + b))\n    if (a - b) % 2 == 0:\n        ass += (b - a + 2) // 2\n    return ass\n\n\ndef comba(n, x):\n    return (math.factorial(n) // math.factorial(n - x)) // math.factorial(x)\n\n\ndef eq(a, b):\n    return abs(a - b) <= EPS\n\n\nn, ta = ria()\nvs = ria()\nts = ria()\nks = []\nup = 0\ndown = sum(vs)\nfor i in range(n):\n    ks.append((ts[i], vs[i]))\n    up += ts[i] * vs[i]\nks.sort()\nif up / down > ta:\n\n    if min(ts)>ta:\n        print('0')\n        return\n\n    ks = list(reversed(ks))\n\n    for t, v in ks:\n        if down == 0:\n            print(0)\n            return\n        if eq(up / down, ta):\n            print(down)\n            return\n        if (up - t * v) / (down - v) > ta or eq((up - t * v) / (down - v), ta):\n            up -= t * v\n            down -= v\n            continue\n\n        l, r = 0, v\n\n        up -= t * v\n        down -= v\n\n        while r - l > EPS:\n            m = (l + r)/2\n            if (up + t * m) / (down + m)>ta:\n                r=m\n            else:\n                l=m\n        print(down+l)\n        return\n\n\nelse:\n\n    if max(ts) < ta:\n        print('0')\n        return\n    for t, v in ks:\n        if down == 0:\n            print(0)\n            return\n        if eq(up / down, ta):\n            print(down)\n            return\n        if (up - t * v) / (down - v) < ta or eq((up - t * v) / (down - v), ta):\n            up -= t * v\n            down -= v\n            continue\n\n        l, r = 0, v\n\n        up -= t * v\n        down -= v\n\n        while r - l > EPS:\n            m = (l + r)/2\n            if (up + t * m) / (down + m)<ta:\n                r=m\n            else:\n                l=m\n        print(down+l)\n        return\n"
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
