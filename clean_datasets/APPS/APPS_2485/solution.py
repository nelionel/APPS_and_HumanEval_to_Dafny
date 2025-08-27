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
        _SRC = "#!/usr/bin/env python3\nimport sys\nimport numpy as np\n\ninput = sys.stdin.readline\n\n\ndef S():\n    return input().rstrip()\n\n\ndef I():\n    return int(input())\n\n\ndef MI():\n    return list(map(int, input().split()))\n\n\nH, W, M = MI()\n\nR = np.zeros(H + 1)\nC = np.zeros(W + 1)\nbombs = []\nfor _ in range(M):\n    h, w = MI()\n    bombs.append((h, w))\n    R[h] += 1\n    C[w] += 1\n\nR_max = [R == max(R)]\nans = max(R) + max(C)\nC_max = [C == max(C)]\n\ncnt = 0\nfor h, w in bombs:\n    if R_max[0][h] and C_max[0][w]:\n        cnt += 1\n\nif cnt == np.count_nonzero(R_max) * np.count_nonzero(C_max):\n    print((int(ans - 1)))\nelse:\n    print((int(ans)))\n"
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
