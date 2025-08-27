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
        _SRC = "import copy\n\ns=input()\nl=len(s)\nans=0\n\nif l==1:\n  ans+=int(s)\n  print(ans)\n  \nelse:\n  for i in range(2**(l-1)):\n    t=copy.deepcopy(s)\n    f=[]\n    ch=0\n    for j in range(l-1):\n      if ((i>>j)&1):\n        t=t[:j+1+ch]+'+'+t[j+1+ch:]\n        ch+=1\n     \n    if '+' in t:\n      \n      y=list(map(int,t.split('+')))\n      for u in y:\n        ans+=u\n    else:\n      ans+=int(t)\n      \n  print(ans)"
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
