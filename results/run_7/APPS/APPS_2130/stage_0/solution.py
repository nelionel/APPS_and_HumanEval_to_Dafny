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
        _SRC = "n=int(input())\ns=[[] for i in range(60)]\nfor b in list(map(int,input().split())):\n\tfor i in range(59,-1,-1):\n\t\tif b>>i&1:\n\t\t\ts[i].append(b)\n\t\t\tbreak\nans=[]\ncur=0\nfor i in range(n):\n\tfl=False\n\tfor j in range(60):\n\t\tif s[j]!=[] and cur>>j&1==0:\n\t\t\tans.append(s[j][-1])\n\t\t\tcur^=s[j][-1]\n\t\t\ts[j].pop()\n\t\t\tfl=True\n\t\t\tbreak\n\tif not fl:\n\t\tprint('No')\n\t\treturn\nprint('Yes')\nprint(' '.join(str(i) for i in ans))"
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
