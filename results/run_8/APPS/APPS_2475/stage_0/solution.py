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
        _SRC = "import os\nimport sys\n\nif os.getenv(\"LOCAL\"):\n    sys.stdin = open(\"_in.txt\", \"r\")\n\nsys.setrecursionlimit(2147483647)\nINF = float(\"inf\")\n\nN = int(sys.stdin.readline())\nS = list(map(int, sys.stdin.readline().split()))\n\n\ndef count_max(diff):\n    # \u5de6\u53f3\u5bfe\u79f0\u306b diff \u9593\u9694\u3067\u3068\u308b\u3068\u304d\u306e\u6700\u5927\n    b = 0\n    a = N - 1\n    ret = 0\n    cumsum = 0\n    while diff < a and a != b and b - a != diff:\n        cumsum += S[b] + S[a]\n        ret = max(ret, cumsum)\n        b += diff\n        a -= diff\n    return ret\n\n\nans = 0\nfor diff in range(1, N // 2 + 1):\n    ans = max(ans, count_max(diff))\nprint(ans)\n"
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
