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
        _SRC = "from operator import itemgetter\n#int(input())\n#map(int,input().split())\n#[list(map(int,input().split())) for i in range(q)]\n#print(\"YES\" * ans + \"NO\" * (1-ans))\nn,k =  map(int,input().split())\nsi = list(map(int,input().split()))\nnum = 10**5 * 2 + 1\nai = [0] * num\nfor i in range(n):\n    ai[si[i]] += 1\nnum3 = num\nnum = max(ai) + 1\nai2 = [[] for i in range(num)]\nfor i in range(num3):\n    if ai[i] != 0:\n        ai2[ai[i]] += [[i,1,ai[i]]]\ni = num-1\nwhile k > 0:\n    for j in ai2[i]:\n        if k == 0:\n            break\n        num2 =  j[2] // (j[1]+1)\n        ai2[num2] += [[j[0],j[1]+1,j[2]]]\n        print(j[0],end=\" \")\n        k -= 1\n    i -= 1\n    \n"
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
