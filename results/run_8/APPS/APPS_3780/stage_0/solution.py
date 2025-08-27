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
        _SRC = "import math\nx1, y1, x2, y2 = list(map(int, input().split(' ')[:4]))\nu_max, tau = list(map(int, input().split(' ')[:2]))\nvx, vy = list(map(int, input().split(' ')[:2]))\nwx, wy = list(map(int, input().split(' ')[:2]))\n\nA = (x2 - x1, y2 - y1)\nv = (-vx, -vy)\nw = (-wx, -wy)\n\nB = (A[0] + tau * v[0], A[1] + tau * v[1])\n\n\ndef solve_sqr_eq(a, b, c):\n    d = b**2 - 4*a*c\n    if d >= 0:\n        return ((-b + math.sqrt(d)) / (2*a), (-b - math.sqrt(d)) / (2*a))\n    else:\n        return None\n\n\na = v[0]**2 + v[1]**2 - u_max**2\nb = 2 * A[0] * v[0] + 2 * A[1] * v[1]\nc = A[0]**2 + A[1]**2\nr = solve_sqr_eq(a, b, c)\n\nif r is not None:\n    t1, t2 = r\n    t_min = min(t1, t2)\n    t_max = max(t1, t2)\n    if 0 <= t_min <= tau:\n        print(t_min)\n        return\n    if 0 <= t_max <= tau:\n        print(t_max)\n        return\n\n\na = w[0]**2 + w[1]**2 - u_max**2\nb = 2 * B[0] * w[0] + 2 * B[1] * w[1] - u_max**2 * 2 * tau\nc = B[0]**2 + B[1]**2 - u_max**2 * tau**2\nr = solve_sqr_eq(a, b, c)\n\nif r is not None:\n    t1, t2 = r\n    t_min = min(t1, t2)\n    t_max = max(t1, t2)\n    if 0 <= t_min :\n        print(t_min + tau)\n        return\n    if 0 <= t_max:\n        print(t_max + tau)\n        return\n"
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
