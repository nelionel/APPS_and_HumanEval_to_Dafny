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
        _SRC = "n=int(input())\nstring = input()\nq1,q2,B,C=[],[],[],[]\nA=0\nfor i in range(n):\n    if string[i] == \"D\":\n        q1.append(i)\n    else:\n        q2.append(n-1-i)\n\nfor i in range(len(q1)):\n    A+=(q1[i]-i)*2+1\n    B.append(A)\n\nA=0\ntemp = []\nfor i in range(len(q2)):\n    A+=(q2[len(q2)-1-i]-i)*2+1\n    C.append(A)\nC.reverse()\n\nB=list(map(str,B+C))\nprint(\" \".join(B))\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n"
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
