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
        _SRC = "n,k = map(int,input().split())\n\ncnt1,cnt2 = 0,0\nif k%2 == 1:\n    for i in range(1,n+1):\n        if i%k == 0:\n            cnt1 +=1\n    print(cnt1**3)\nelse:\n    for i in range(1,n+1):\n        if  i%k == k//2:\n            cnt2 += 1\n    for i in range(1,n+1):\n        if i%k == 0:\n            cnt1 +=1\n    print(cnt1**3+cnt2**3)"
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
