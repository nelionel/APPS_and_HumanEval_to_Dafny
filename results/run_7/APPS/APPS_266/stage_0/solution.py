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
        _SRC = "M,S=list(map(int,input().split()))\n\nif S==0 and M==1:\n  print('0 0')\n  return\nelif S==0 or M*9 < S:\n  print('-1 -1')\n  return\n\nm,s=M,S\nl=[]\nif s<=(m-1)*9+1:\n  l.append(1)\n  s-=1\nwhile len(l)<m:\n  r = (m-len(l)-1)*9\n  if s<=r:\n    l.append(0)\n  else:\n    l.append(s-r)\n    s-=s-r\n\nm,s=M,S\nh=[]\nwhile s>=9:\n  h.append(9)\n  s-=9\nwhile len(h)<m:\n  h.append(s)\n  s=0\n\nprint(''.join(repr(x) for x in l), ''.join(repr(x) for x in h))\n\n"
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
