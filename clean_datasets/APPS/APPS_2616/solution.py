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
        _SRC = "from math import *\nfrom collections import *\nfrom random import *\nfrom bisect import *\nimport sys\ninput=sys.stdin.readline\nt=int(input())\nwhile(t):\n    t-=1\n    n=int(input())\n    a=list(map(int,input().split()))\n    z=a.count(1)\n    if(z==n):\n        if(z%2):\n            print(\"First\")\n        else:\n            print(\"Second\")\n    else:\n        tu=0\n        for i in a:\n            if(i!=1):\n                break\n            else:\n                tu+=1\n        if(tu%2):\n            print(\"Second\")\n        else:\n            print(\"First\")\n"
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
