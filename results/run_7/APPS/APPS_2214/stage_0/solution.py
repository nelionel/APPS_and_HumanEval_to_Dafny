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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn, m = list(map(int, input().split()))\nl = []\nfor _ in range(n):\n    l.append(input().strip())\n\ndef witch(s):\n    out = 0\n    if s[0] != s[1]:\n        out += 2\n    if s[1] != s[2]:\n        out += 1\n    return out\n\nif n >= 4 and m >= 4:\n    print(-1)\nelse:\n    if n < m:\n        n, m = m, n\n        l = [''.join([l[j][i] for j in range(m)]) for i in range(n)]\n    if m == 1:\n        print(0)\n    elif m == 2:\n        even = 0\n        odd = 0\n        first = l.pop(0)\n        if first == '00' or first == '11':\n            odd += 1\n        else:\n            even += 1\n        for nex in l:\n            if nex == '00' or nex == '11':\n                odd, even = even + 1, odd\n            else:\n                odd, even = even, odd + 1\n        print(min(even, odd))\n    elif m == 3:\n        #ee, eo, oe, oo = [0, 0, 0 ,0]\n        ll = [0, 0, 0, 0]\n        for nex in l:\n            ll.reverse()\n            ll[witch(nex)] += 1\n        print(n - max(ll))\n        \n        \n"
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
