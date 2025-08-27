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
        _SRC = "def prog():\n    n = int(input())\n    inp = list(map(int,input().split()))\n    ans = 0\n    for i in range(len(inp)):\n        x,y = 0 ,0\n        for j in range(i,len(inp)):\n            x+=inp[j]\n            y+=100\n            if(x>y):\n                ans = max(ans,(j-i)+1)\n    print(ans)\nprog()"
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
