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
        _SRC = "\n\nn, B = list(map(int, input().split()))\n\nA = [int(x) for x in input().split()]\n\nodd, even = 0, 0\n\ncuts = []\n\nfor i in range(n - 1):\n    if A[i] % 2 == 0:\n        even += 1\n    else:\n        odd += 1\n    if odd == even:\n        cuts += [(abs(A[i] - A[i + 1]), i)]\n\ncuts.sort()\n\nresult = 0\n\nfor cost, _ in cuts:\n    if cost <= B:\n        B -= cost\n        result += 1\n\n\nprint(result)\n"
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
