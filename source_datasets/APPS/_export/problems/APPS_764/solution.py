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
        _SRC = "from collections import deque\nimport math\n\nnum = int(input())\nx = tuple(map(int, list(input())))\n\n#if x == \"0\"*num: print(num); return\n\ninteger = 0\n\ndic = dict()\n\nfor i in range(1,num+1):\n    a = math.gcd(i,num)\n    if a in dic:\n        integer += dic[a]\n    else:\n        lijst = [0]*a\n        \n        for j in range(num):\n            b = j%a\n            lijst[b] += x[j]\n\n        for k in range(a):\n            if lijst[k]%2 != 0:\n                dic[a] = 0\n                break\n        else:\n            integer += 1\n            dic[a] = 1\nprint(integer)"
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
