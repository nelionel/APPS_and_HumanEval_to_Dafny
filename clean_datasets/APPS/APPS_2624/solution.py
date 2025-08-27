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
        _SRC = "import sys\nN, Q = map(int, input().split())\nA = list(map(int, input().split()))\nSign = [0]*(3+10**5)\nSX = [tuple(sys.stdin.readline().split()) for _ in range(Q)]\nmini = 3 + 10**5\nSign = [0]*(3+10**5)\nkeep = 1\nfor (s, x) in SX[::-1]:\n    x = int(x)\n    ax = abs(x) + int((s == '>') ^ (x < 0))\n    sin = 1 if s == '<' else -1\n    if mini > ax:\n        t = sin*keep\n        for i in range(mini-1, ax-1, -1):\n            Sign[i] = t\n        mini = ax\n    keep *= (2*(s == '>') - 1) * (2*(0 < x) - 1)\nAns = [None]*N\nfor i, a in enumerate(A):\n    s = Sign[abs(a)]\n    if s == 0:\n        s = (2*(a > 0) - 1)*keep\n    Ans[i] = s*abs(a)\nprint(*Ans)"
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
