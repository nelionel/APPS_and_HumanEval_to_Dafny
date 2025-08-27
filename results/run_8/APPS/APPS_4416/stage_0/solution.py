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
        _SRC = "from sys import stdin\n\nn,k = list(map(int, stdin.readline().strip().split(' ')))\n\nAB = []\nA = []\nB = []\n\nfor i in range(n):\n    t,a,b = list(map(int, stdin.readline().strip().split(' ')))\n    if a == 1 and b == 1:\n        AB.append(t)\n    elif a == 1:\n        A.append(t)\n    elif b == 1:\n        B.append(t)\n\nAB.sort()\nA.sort()\nB.sort()\n\nans = 0\nabi = 0\nai = 0\nbi = 0\nisPossible = True\nfor i in range(k):\n    if abi == len(AB) and (ai == len(A) or bi == len(B)):\n        isPossible = False\n        break\n    if abi == len(AB):\n        ans += (A[ai] + B[bi])\n        ai += 1\n        bi += 1\n        continue\n    if ai == len(A) or bi == len(B):\n        ans += AB[abi]\n        abi += 1\n        continue\n    if A[ai] + B[bi] <= AB[abi]:\n        ans += (A[ai] + B[bi])\n        ai += 1\n        bi += 1\n        continue\n    ans += AB[abi]\n    abi += 1\n    continue\nif isPossible:\n    print(ans)\nelse:\n    print(-1)\n\n\n"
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
