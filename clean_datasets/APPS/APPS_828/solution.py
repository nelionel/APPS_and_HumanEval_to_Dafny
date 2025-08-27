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
        _SRC = "n,s = map(int,input().split())\nA = list(map(int,input().split()))\nif A[s-1] != 0:\n    per = 1\n    A[s-1] = 0\nelse:\n    per = 0\nA.sort()\nmaxs = max(A)\nans = [0] * (maxs + 1)\nanswer = maxs + 1\no = -1\nfor j in range(n):\n    if A[j] == 0:\n        o += 1\n    \n    if ans[A[j]] == 0:\n        ans[A[j]] = 1\n        answer -= 1\nan = per + max(o, answer)\n\nfor j in range(n-2,-1,-1):\n    \n    for t in range(A[j+1]-1, A[j] -1,-1):\n        if ans[t] == 0:\n            answer -= 1\n    \n    an = min(an, per + max(answer,o+n - j - 1))\nprint(an)"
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
