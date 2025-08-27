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
        _SRC = "import sys\n\nimport numpy as np\n\nsys.setrecursionlimit(10000)\nINF = float('inf')\n\nN = int(sys.stdin.readline())\nA = [list(map(int, sys.stdin.readline().split())) for _ in range(N)]\nA = np.array(A, dtype=float) + np.diag([np.inf] * N)\n\nuseless = np.zeros((N, N), dtype=bool)\nimpossible = np.zeros((N, N), dtype=bool)\nfor via in range(N):\n    # R[i][j]: i -> via -> j \u306e\u8ddd\u96e2\n    R = sum(np.meshgrid(A[via], A[via]))\n    useless |= R == A\n    impossible |= R < A\n\nif (impossible ^ np.eye(N, dtype=bool)).sum():\n    print((-1))\nelse:\n    print((int(A[~useless].sum() // 2)))\n"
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
