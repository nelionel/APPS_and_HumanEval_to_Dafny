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
        _SRC = "import numpy as np\n \nN, T = map(int, input().split())\ndata = []\nfor i in range(N):\n  a, b = map(int, input().split())\n  data.append((a,b))\ndata.sort()\ndata = np.array(data)\n\ndp = np.zeros(T)\nans = 0\nfor a, b in data:\n    ans = max(ans,dp[-1]+b)\n    if a< T:\n        newtable = dp[:T-a] + b\n        dp[a:] = np.maximum(dp[a:], newtable)\n\nprint(int(ans))"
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
