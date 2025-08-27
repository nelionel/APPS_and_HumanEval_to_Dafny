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
        _SRC = "from collections import *\ndef go():\n n,s,t=int(input()),input(),input()\n if Counter(s)!=Counter(t): return -1\n ans=0\n for i in range(n):\n  k=0\n  for j in range(i,n):\n   while k<n and s[k] != t[j]: k += 1\n   if k == n: break\n   k += 1\n   ans = max(ans, j-i+1)\n return n-ans\nfor _ in range(int(input())):\n print(go())"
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
