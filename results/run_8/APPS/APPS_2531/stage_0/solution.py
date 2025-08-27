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
        _SRC = "l=[]\r\nfor _ in range(int(input())):\r\n\tl.append(int(input()))\r\navg=0;l.sort()\r\nfor i in range(0,len(l)):\r\n\tj=0;n=len(l)-1\r\n\twhile j<n:\r\n\t\ts=l[j]+l[n]\r\n\t\tif s>2*l[i]:\r\n\t\t\tn-=1\r\n\t\telif s<2*l[i]:\r\n\t\t\tj+=1\r\n\t\telse:\r\n\t\t\tavg+=1;break\r\nprint(avg)"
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
