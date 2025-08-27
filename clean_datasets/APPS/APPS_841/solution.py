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
        _SRC = "# TAIWAN NUMBER ONE!!!!!!!!!!!!!!!!!!!\n# TAIWAN NUMBER ONE!!!!!!!!!!!!!!!!!!!\n# TAIWAN NUMBER ONE!!!!!!!!!!!!!!!!!!!\nfrom sys import stdin, stdout\nfrom itertools import accumulate\n\nT = int(input())\n#s = input()\n#N,M,K,Q = [int(x) for x in stdin.readline().split()]\n#arr = [int(x) for x in stdin.readline().split()]\n\ncheck = [0]*45000\n\ns = 0\nfor i in range(1,45001):\n    s += i\n    check[i-1] = s\n\nfor i in range(T):\n    N = int(input())\n\n    if N in check:\n        idx = check.index(N)\n        idx += 2\n        print('1','3'*idx,'7',sep='',end='\\n')\n\n    else:\n        # find largest number < N in check\n        target = max(num for num in check if num < N)\n        three = check.index(target)\n\n        d = N - target\n\n        print('1','3'*2,'7'*d,'3'*(three),'7',sep='',end='\\n')"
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
