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
        _SRC = "x=int(input())\nh,m=list(map(int,input().split()))\ndef ok(mm):\n  while mm<0: mm+=1440\n  hh=mm//60\n  mm=mm%60\n  return hh%10==7 or hh//10==7 or mm%10==7 or mm//10==7\nfor y in range(999):\n  if ok(h*60+m-y*x):\n    print(y)\n    return\n"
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
