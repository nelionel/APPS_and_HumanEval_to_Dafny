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
        _SRC = "import sys\n\nn, k = list(map(int, sys.stdin.readline().strip().split()))\nL = []\nR = []\nA = []\nfor i in range (0, n):\n    x = list(map(int, sys.stdin.readline().strip().split()))\n    L.append(x[0])\n    R.append(x[1])\n    A.append(x[2])\nL.append(R[-1])\ni = n-1\nx = 0\ny = 0\nans = 0\nv = True\nN = [0 for i in range (0, n)]\nwhile i >= 0:\n    if R[i] == L[i+1]:\n        x = max(x + A[i] - k * (R[i] - L[i]), 0)\n        N[i] = x\n    else:\n        x = max(A[i] - k * (R[i] - L[i]), 0)\n        N[i] = x\n    if N[i] > k:\n        v = False\n    i = i - 1\nm = k\nN.append(0)\ni = 0\nwhile i < n and v == True:\n    if m < N[i]:\n        ans = ans + m\n        m = k\n    m = m - A[i]\n    ans = ans + A[i]\n    while m < 0:\n        m = m + k\n    i = i + 1\nif v == True:\n    print(ans)\nelse:\n    print(-1)"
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
