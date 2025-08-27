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
        _SRC = "def mask(n):\n  if not n: return 0;\n  m = 1\n  while not (m & n):\n    m *= 2\n  return m\n  \nn, T = list(map(int, input().split()))\nfor t in range(T):\n  cur = int(input())\n  for ch in input():\n    m = mask(cur)\n    #print(ch, \":\", m, cur, \"->\", end = \" \")\n    if ch == \"U\":\n      next = (cur - m) | (m * 2)\n      if next < n: cur = next\n    elif ch == \"L\" and m > 1:\n      cur -= m//2\n    elif ch == \"R\" and m > 1:\n      cur += m//2\n    #print(cur)\n  print(cur)  \n"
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
