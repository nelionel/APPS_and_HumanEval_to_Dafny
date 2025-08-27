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
        _SRC = "def solve():\n  N,M,K = map(int, input().split())\n  A = list(map(int, input().split()))\n  B = list(map(int, input().split()))\n  ret = 0\n\n  A_cusum = [0]\n  A_border_index = 0 # \u8d85\u3048\u308b\u3068\u304d\u306eindex\n  for a_ in A:\n    A_end = A_cusum[-1]\n    if A_end+a_ > K:\n      break\n\n    A_cusum.append(A_end+a_)\n    \n  A_border_index = len(A_cusum)-1\n  ret = A_border_index\n\n  B_cusum = [0]\n  B_border_index = 0\n  \n  while A_border_index >= 0 and B_border_index < M:\n\n    while B_border_index < M:\n      B_end = B_cusum[-1]\n      b_ = B[B_border_index]\n\n      if A_cusum[A_border_index]+B_end+b_ > K:\n        break\n\n      B_cusum.append(B_end+b_)\n      B_border_index += 1\n\n    ret = max(ret, A_border_index+B_border_index)\n    A_border_index -= 1\n\n  print(ret)\n  \nsolve()"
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
