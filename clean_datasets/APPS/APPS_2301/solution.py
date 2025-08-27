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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn = int(input())\nx = sorted(list(map(int, input().split())))\na, b = x[:n//2], x[n//2:]\ntmp = []\nfor i in range(n//2):\n    tmp.append(b[i])\n    tmp.append(a[i])\nif n % 2:\n    tmp.append(b[-1])\ncnt = 0\nfor i in range(1, n-1, 2):\n    if tmp[i+1] > tmp[i] < tmp[i-1]:\n        cnt += 1\nprint(cnt)\nprint(*tmp)"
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
