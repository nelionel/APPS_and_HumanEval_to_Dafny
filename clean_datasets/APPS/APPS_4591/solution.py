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
        _SRC = "a,b,c,x,y = list(map(int,input().split()))\n\nif (a + b) <= 2 * c:\n  print((a * x + b * y))\nelse:\n  max_c = max(x,y)\n  min_c = min(x,y)\n  AB = 2 * c * max_c\n  if x > y:\n    SP = ((x - min_c) * a) + (2 * c * min_c)\n  else:\n    SP = ((y - min_c) * b) + (2 * c * min_c)\n  print((min(AB,SP)))\n"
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
