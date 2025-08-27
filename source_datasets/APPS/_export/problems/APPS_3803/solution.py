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
        _SRC = "H_y,A_y,D_y = list(map(int,input().split()))\nH_m,A_m,D_m = list(map(int,input().split()))\nh,a,d = list(map(int,input().split()))\nans = 10**20\nfor A_buy in range(max(0,H_m+D_m-A_y)+1):\n  for D_buy in range(max(0,A_m-D_y)+1):\n    damage = A_y + A_buy - D_m\n    cost = A_buy * a + D_buy * d\n    if damage > 0 and cost < ans:\n      time = (H_m+damage-1)//damage\n      H_left = H_y - time * max(0, A_m - D_y - D_buy)\n      if H_left <= 0: cost += h * (1-H_left)\n      if cost < ans: \n        ans = cost\nprint(ans)\n"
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
