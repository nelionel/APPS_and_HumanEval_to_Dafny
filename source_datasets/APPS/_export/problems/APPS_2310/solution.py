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
        _SRC = "t = int(input())\nfor i in range(t):\n    input()\n    m,k = map(int,input().split())\n    ak = list(map(int,input().split()))\n    ak2 = [0]*k\n    tjrj = [list(map(int,input().split())) for j in range(m-1)]\n    num = 0\n    num2 = 0\n    num3 = 100002\n    for j in range(m-1):\n        if num2 == 1 or tjrj[j][1] == 0:\n            if tjrj[j][0] != 0:\n                ak[tjrj[j][0]-1] -= 1\n            else:\n                num += 1\n        else:\n            for z in range(k):\n                    if ak[z] - num < 1:\n                        ak2[z] = 1\n            num2 = 1\n            if tjrj[j][0] != 0:\n                ak[tjrj[j][0]-1] -= 1\n            else:\n                num += 1\n            for f in range(j,m-1):\n                if tjrj[f][0] != 0:\n                    ak2[tjrj[f][0]-1] = 0\n            for f in range(k):\n                if ak2[f] == 1:\n                    if num3 > ak[f]:\n                        num3 = ak[f]\n            num -= num3\n    for z in range(k):\n        if ak[z] - num < 1 or ak2[z] == 1:\n            print(\"Y\",end=\"\")\n        else:\n            print(\"N\",end=\"\")\n    print()\n"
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
