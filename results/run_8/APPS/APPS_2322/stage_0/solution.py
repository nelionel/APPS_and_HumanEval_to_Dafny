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
        _SRC = "n,m = map(int, input().split())\nA = [0] * n\nfor i in range(n):\n    A[i] = input()\n    for j in range(m):\n        if A[i][j] == 'S':\n            per1,per2 = i,j\n            \nt1, t2 = per1, per2\nend1,end2 = per1,per2\nwhile True:\n    \n    \n    if per1 > 0 and (t1 != per1 - 1 or t2 != per2) and (A[per1-1][per2] == '*' or A[per1-1][per2] == 'S'):\n        t1 = per1\n        t2 =per2\n        per1 -=1\n        print('U', end ='')\n    elif per1 < n-1 and (t1 != per1 + 1 or t2!= per2) and (A[per1+1][per2] == '*' or A[per1+1][per2] == 'S'):\n        t1 = per1\n        t2 = per2\n        per1 += 1\n        print('D', end ='')\n    elif per2 > 0 and (t1!=per1 or t2  !=per2 - 1) and (A[per1][per2-1] == '*' or A[per1][per2-1] == 'S'):\n        t1 = per1\n        t2 = per2\n        per2 -=1\n        print('L', end ='')\n    elif per2 < m -1 and (t1!= per1 or t2 != per2+1) and (A[per1][per2+1] == '*' or A[per1][per2+1] == 'S'):\n        t1 = per1\n        t2 = per2\n        per2 += 1\n        print('R', end ='')\n    if end1 == per1 and end2 == per2:\n        break\n    \n        \n"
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
