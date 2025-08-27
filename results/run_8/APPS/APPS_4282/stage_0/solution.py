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
        _SRC = "n = int(input())\n\nA = [-1]\nans = [1]\n\nfor i in range(n):\n    A.append(tuple(map(int, input().split())))\n\na = A[1][0]\nb = A[1][1]\n\nc = A[a][0]\nd = A[a][1]\n\nif b == c or b == d:\n    ans.append(a)\n    ans.append(b)\nelse:\n    ans.append(b)\n    ans.append(a)\n\nwhile len(ans) != n:\n    p = A[ans[-2]]\n    \n    if p[0] == ans[-1]:\n        ans.append(p[1])\n    else:\n        ans.append(p[0])\n\nfor i in ans:\n    print(i, end=' ')"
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
