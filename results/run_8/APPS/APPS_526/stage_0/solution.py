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
        _SRC = "n, m = [int(i) for i in input().split()]\nA = []\nC = []\nfor i in range(n):\n    B = [int(j) for j in input().split()]\n    A.append(B)\n    C.append(sorted(list(set(B))))\n\nxor = 0\nans = []\n\nfor i in range(n):\n    xor ^= A[i][0]\n    ans.append(1)\n\nif xor==0:\n    found = 0\n    for trial in range(n-1, -1, -1):\n        newxor = xor^A[trial][0]\n        if found==1:\n            break\n        for j in range(m):\n            if A[trial][j]^newxor!=0:\n                ans[trial] = j+1\n                found = 1\n                break\n        if found==1:\n            break\n    if found:\n        print('TAK')\n        print(*ans)\n    else:\n        print('NIE')\nelse:\n    print('TAK')\n    print(*ans)\n"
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
