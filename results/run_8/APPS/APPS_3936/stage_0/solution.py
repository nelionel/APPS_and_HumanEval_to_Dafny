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
        _SRC = "N=int(input())\nl=\"\"\nmod=10**9+7\nSa=list(input())\nSb=list(input())\nfor i in range(N):\n   if Sa[i]==Sb[i]:\n      l+=\"X\"\n   else:\n      l+=\"Y\"\nl=l.replace(\"YY\",\"Y\")\nans=6 if l[0]==\"Y\" else 3\nfor i in range(1,len(l)):\n   if l[i]==\"Y\" and l[i-1]==\"Y\":\n      ans*=3\n   if l[i]==\"X\" and l[i-1]==\"X\":\n      ans*=2\n   if l[i]==\"Y\" and l[i-1]==\"X\":\n      ans*=2\n   ans=ans%mod\nprint(ans)"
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
