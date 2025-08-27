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
        _SRC = "# You lost the game.\nn, a, b = map(int, input().split())\ndem = n//2 + n%2\ni = 1\nwhile dem > 0 and i <= a:\n    dem -= b//2 + (i%2)*(b%2)\n    i += 1\nif dem > 0:\n    print(-1)\nelse:\n    dem = n//2 + n%2\n    demo = [2*k+1 for k in range(dem)]\n    rep = [2*k for k in range(1,n//2+1)]\n    d = 0\n    r = 0\n    l = 0\n    for i in range(a):\n        l = 1-l\n        e = l\n        for j in range(b):\n            if e and d < dem:\n                print(demo[d],end=\" \")\n                d += 1\n            elif e == 0 and r < n//2:\n                print(rep[r],end=\" \")\n                r += 1\n            else:\n                print(0,end=\" \")\n            e = 1-e\n        print()\n    \n    "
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
