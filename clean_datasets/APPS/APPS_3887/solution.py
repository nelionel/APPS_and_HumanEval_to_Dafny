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
        _SRC = "#!/bin/python3\n\na = input()\nwhile a:\n    expr, n = a.split('=')\n    n = int(n.strip())\n    pos = 1\n    neg = 0\n    sg = [1]\n    for c in expr:\n        if c == '+':\n            pos += 1\n            sg.append(1)\n        elif c == '-':\n            neg += 1\n            sg.append(0)\n    csum = pos - neg\n    rez = []\n    for i in sg:\n        if csum < n:\n            if i > 0:\n                v = min(n-csum, n-1)\n                csum += v\n                rez.append(1+v)\n            else:\n                rez.append(-1)\n        else:\n            if i > 0:\n                rez.append(1)\n            else:\n                v = min(csum - n, n-1)\n                csum -= v\n                rez.append(-1-v)\n    if csum == n:\n        print(\"Possible\")\n        ans = str(rez[0])\n        for j in rez[1:]:\n            ans += \" \" + (\"+\" if j > 0 else \"-\") + \" \"\n            ans += str(abs(j))\n        ans += \" = \" + str(n)\n        print(ans)\n    else:\n        print(\"Impossible\")\n    break\n    a = input()\n"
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
