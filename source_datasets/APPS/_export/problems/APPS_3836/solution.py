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
        _SRC = "n=int(input())\na=[];b=[];c=[];d=[]\nfor i in range(n):\n    opt,num=[int(x) for x in input().split()]\n    if opt==0:\n        a.append(num)\n    if opt==10:\n        b.append(num)\n    if opt==1:\n        c.append(num)\n    if opt==11:\n        d.append(num)\nans=0\nans+=sum(d)\nb.sort(reverse=True)\nc.sort(reverse=True)\nif len(b)<len(c):\n    ans+=sum(b)+sum(c[0:len(b)])\n    a.extend(c[len(b):])\nelse:\n    ans+=sum(c)+sum(b[0:len(c)])\n    a.extend(b[len(c):])\na.sort(reverse=True)\nans+=sum(a[0:len(d)])\nprint(ans)"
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
