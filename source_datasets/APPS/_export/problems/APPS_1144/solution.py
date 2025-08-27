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
        _SRC = "match = 0\nnonmatch = 0\ncount = 0\n\ndef calc_match(s, t, p):\n  nonlocal match\n  nonlocal nonmatch\n  nonlocal count\n  if p == len(s)-len(t):\n    return\n  if p+len(t) < len(s):\n    if s[p+len(t)] == '?':\n      count -= 1\n    elif s[p+len(t)] == t[-1]:\n      match -= 1\n    else:\n      nonmatch -= 1\n  match, nonmatch = nonmatch, match\n  if p+len(t) < len(s):\n    if s[p] == '?':\n      count += 1\n    elif s[p] == 'a':\n      match += 1\n    else:\n      nonmatch += 1\n\ndef init_match(s, t):\n  nonlocal match\n  nonlocal nonmatch\n  nonlocal count\n  p = len(s)-len(t)\n  for i in range(len(t)):\n    if s[p+i] == '?':\n      count += 1\n    elif s[p+i] == t[i]:\n      match += 1\n    else:\n      nonmatch += 1\n\n\n\nn = int(input())\ns = input()\nm = int(input())\nt = \"\"\nfor i in range(m):\n  if i%2==0:\n    t = t + 'a'\n  else:\n    t = t + 'b'\n\ninit_match(s,t)\n\ndp = []\nfor i in range(n+3):\n  dp.append((0, 0))\n\np = n-m\nwhile p >= 0:\n  calc_match(s, t, p)\n  if nonmatch == 0:\n    if dp[p+1][0] == dp[p+m][0]+1:\n      dp[p] = (dp[p+1][0], min(dp[p+1][1], dp[p+m][1]+count))\n    elif dp[p+1][0] > dp[p+m][0]+1:\n      dp[p] = dp[p+1]\n    else:\n      dp[p] = (dp[p+m][0]+1, dp[p+m][1]+count)\n  else:\n    dp[p] = dp[p+1]\n  p -= 1\n\nprint(dp[0][1])"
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
