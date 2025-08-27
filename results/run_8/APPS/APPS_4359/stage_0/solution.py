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
        _SRC = "import math\na = []\nfor i in range(5):\n    a.append(int(input()))\nsum = 0\nr =10\nfor i in range(5):\n  if a[i] % 10 ==0:\n    sum+=a[i]\n  elif a[i] % 10 !=0:\n    r = min(r,a[i]%10)\n    sum+= (10*math.ceil(a[i]/10))\nprint(sum-10+r)"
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
