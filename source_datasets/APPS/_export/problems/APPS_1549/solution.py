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
        _SRC = "from bisect import bisect_left as bl\nimport sys\n\nN, M, Q = map(int, sys.stdin.readline().split())\ncount = [0] * (M + 1)\nA = []\nfor a in sys.stdin.readline().split():\n    a = int(a)\n    A.append(count[a] * M + a)\n    count[a] += 1\nA.sort()\nA = [a - i for i, a in enumerate(A, 1)]\nfor _ in range(Q):\n    q = int(sys.stdin.readline()) - N\n    if q > A[-1]:\n        q += N\n    else:\n        q += bl(A, q)\n    sys.stdout.write(f'{(q - 1) % M + 1}\\n')"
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
