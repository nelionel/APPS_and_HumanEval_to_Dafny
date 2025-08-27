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
        _SRC = "#\u5199\u7d4c\n#https://atcoder.jp/contests/abc167/submissions/13072107\nimport sys\nreadline = sys.stdin.readline\n\ndef resolve():\n    N = int(readline())\n    S = [readline().strip() for i in range(N)]\n    L,R = [],[]\n    D = []\n    for s in S:\n        l, r = 0, 0\n        for c in s:\n            if c == ')':\n                if l > 0:\n                    l -= 1\n                else:\n                    r += 1\n            else:\n                l += 1\n        if l == 0 and r == 0:\n            pass\n        elif l == 0:\n            R.append(r)\n        elif r == 0:\n            L.append(l)\n        else:\n            D.append((l, r))\n    L = sum(L)\n    R = sum(R)\n\n    inc = []\n    dec = []\n    for l,r in D:\n        if l > r:\n            inc.append((l, r))\n        else:\n            dec.append((l, r))\n    \n    inc.sort(key=lambda x:x[1])\n    dec.sort(key=lambda x:-x[1])\n    \n    D = inc + dec\n    \n    for i, (l,r) in enumerate(D):\n        L -= r\n        if L < 0:\n            print('No')\n            return\n        L += l\n    \n    if L == R:\n        print('Yes')\n    else:\n        print('No')\nresolve()"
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
