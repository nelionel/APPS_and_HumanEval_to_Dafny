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
        _SRC = "import sys\ninput = sys.stdin.readline\nn, M = list(map(int, input().split()))\nt = list(map(int, input().split()))\nans = []\ntmp = [0] * 101\nfor i in range(n):\n    num = 0\n    T = t[i]\n    for j in range(1, 101):\n        if T + j * tmp[j] <= M:\n            num += tmp[j]\n            T += j * tmp[j]\n        else:\n            m = M - T\n            num += m // j\n            break\n\n    ans.append(i - num)\n    tmp[t[i]] += 1\n\nprint(*ans)\n"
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
