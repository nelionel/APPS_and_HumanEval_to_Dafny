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
        _SRC = "def main():\n N, K = list(map(int, input().split()))\n \n Apples = [int(x) for x in input().split()]\n \n time = 0 # answer\n # Apples_encountered = [None]  # Binary Search Tree \n \n distinct_apples_condition = None if K & 1 else K >> 1 \n \n already_found = [False] * K \n \n for i in range((N >> 1) + 1):\n  time += 1 \n  for k in (Apples[i], Apples[N - i - 1]):\n   if k < K and k != distinct_apples_condition:\n    if already_found[K - k - 1]:\n     # print(K, k)\n     # print(already_found)\n     return time \n    already_found[k - 1] = True\n  \n \n return -1 \n\n\nprint(main())\n \n \n \n \n \n"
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
