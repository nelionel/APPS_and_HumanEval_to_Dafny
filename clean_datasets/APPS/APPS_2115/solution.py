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
        _SRC = "n=int(input())\na=list(map(int,input().split()))\ni=0\nb=[]\nwhile i+1<n:\n    if a[i]==a[i+1]:\n        a[i+1]=a[i]+1\n        if len(b)>0:\n            a[i]=b.pop()\n        else:\n            i=i+1\n    else:\n        b.append(a[i])\n        i=i+1\nb.append(a[-1])\nprint(len(b))\nprint(*b)"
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
