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
        _SRC = "import collections\nimport math\n\nn ,m = map(int, input().split())\nA = list(map(int, input().split()))\nans, f = [], [0] * n\nf[0] = -1\nfor i in range(1, n):\n    if A[i] != A[i - 1]:\n        f[i] = i - 1\n    else:\n        f[i] = f[i - 1]\nfor i in range(m):\n    l, r, x = map(int, input().split())\n    #q.append([l - 1, r - 1, x])\n    #for i in range(m):\n    if A[r - 1] != x:\n        ans.append(r)\n    elif f[r - 1] >= l - 1:\n        ans.append(f[r - 1] + 1)\n    else:\n        ans.append(-1)\nprint('\\n'.join(str(x) for x in ans))"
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
