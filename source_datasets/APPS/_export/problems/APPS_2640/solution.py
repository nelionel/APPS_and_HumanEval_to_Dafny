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
        _SRC = "import numpy as np\nimport sys\ninput = sys.stdin.readline\n\nH,W = list(map(int,input().split()))\nS=np.array([list(input().rstrip(\"\\n\")) for _ in range(H)]) == '.'\n\nD = np.zeros((H,W),dtype=int)\nU = np.zeros((H,W),dtype=int)\nL = np.zeros((H,W),dtype=int)\nR = np.zeros((H,W),dtype=int)\n\n# \u4e0a\u4e0b\nfor i in range(H):\n  U[i] = (U[i-1] + 1) * S[i]\n  D[-i-1] = (D[-i] + 1) * S[-i-1]\n\n# \u5de6\u53f3\nfor i in range(W):\n  L[:,i] = (L[:,i-1] + 1) * S[:,i]\n  R[:,-i-1] = (R[:,-i] + 1) * S[:,-i-1]\n\nprint((np.max(U+D+L+R)-3))\n"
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
