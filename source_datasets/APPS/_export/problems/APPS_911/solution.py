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
        _SRC = "n,c = list(map(int, input().split()))\nP = list(map(int, input().split()))\nT = list(map(int, input().split()))\na = 0\nt = 0\nfor i in range(n):\n    t += T[i]\n    a += max(0,P[i]-c*t)\nt = 0\nb = 0\nfor i in range(n-1,-1,-1):\n    t += T[i]\n    b += max(0,P[i]-c*t)\nif a > b:\n    print(\"Limak\")\nelif a < b:\n    print(\"Radewoosh\")\nelse:\n    print(\"Tie\")\n"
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
