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
        _SRC = "def INV(a, m) :\n    m0 = m\n    y = 0\n    x = 1 \n    if (m == 1) :\n        return 0 \n    while (a > 1) : \n        q = a // m \n        t = m \n        m = a % m\n        a = t\n        t = y \n        y = x - q * y\n        x = t\n    if (x < 0) :\n        x = x + m0 \n    return x\ndef GCD(a, b):\n  if a == 0: return b\n  return GCD(b%a,a)\ndef solve():\n  n, m, x, y, vx, vy = list(map(int, input().split()))\n  if vx == 0:\n    if x != 0 and x != n:\n      print(\"-1\")\n      return 0\n    ans = [0,0]\n    ans[0] = x\n    if vy < 0: ans[1] = 0\n    else: ans[1] = m\n    print(ans[0],ans[1])\n    return 0\n  if vy == 0:\n    if y != 0 and y != m:\n      print(\"-1\")\n      return 0\n    ans = [0,0]\n    ans[1] = y\n    if vx < 0: ans[0] = 0\n    else: ans[0] = n\n    print(ans[0],ans[1])\n    return 0\n  if vx == -1 and x == 0: vx = 1\n  if vx == 1 and x == n: vx = -1\n  if vy == -1 and y == 0: vy = 1\n  if vy == 1 and y == m: vy = -1\n  g = GCD(n,m)\n  m1 = n\n  m2 = m\n  a1 = -1 * vx * x % m1\n  a2 = -1 * vy * y % m2\n  if a1 % g != a2 % g:\n    print(\"-1\")\n    return 0\n  if GCD(m1//g,m2) == 1:\n    m1 = m1 // g\n  else:\n    m2 = m2 // g\n  m1_bar = INV(m2,m1)\n  m2_bar = INV(m1,m2)\n  k = (a1 * m1_bar*m2 + a2 * m2_bar*m1) % (m1*m2)\n  rowtouch = ((k+m-1)//m) % 2\n  coltouch = ((k+n-1)//n) % 2\n  ans = [0,0]\n  if vx == 1: ans[0] = 0\n  else: ans[0] = n\n  if vy == 1: ans[1] = 0\n  else: ans[1] = m\n  if rowtouch == 1: ans[1] = m-ans[1]\n  if coltouch == 1: ans[0] = n-ans[0]\n  print(ans[0],ans[1])\n  return 0\nsolve()\n"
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
