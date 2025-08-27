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
        _SRC = "p = 10 ** 9 + 7\nn, b, k, x = [int(s) for s in input().split()]\nblock = [int(s) for s in input().split()]\nD = [0 for i in range(10)]\nfor s in block:\n    D[s] += 1\nA = [[0 for t in range(x)]]\npows = [pow(10, 1<<j, x) for j in range(b.bit_length())]\nfor i in range(10):\n    A[0][i%x] += D[i]\nfor j in range(b.bit_length()-1):\n    B = A[-1]\n    C = [sum(B[i]*B[(t - i*pows[j])%x] for i in range(x)) % p for t in range(x)]\n    A.append(C)\nans = None\nfor j in range(b.bit_length()):\n    if (b>>j)&1:\n        if ans is None:\n            ans = A[j][:]\n        else:\n            ans = [sum(A[j][(t - i*pows[j])%x]*ans[i] for i in range(x)) % p for t in range(x)]\nprint(ans[k])\n\n"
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
