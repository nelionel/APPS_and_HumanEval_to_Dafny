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
        _SRC = "import sys\nimport numpy as np\n\nsr = lambda: sys.stdin.readline().rstrip()\nir = lambda: int(sr())\nlr = lambda: list(map(int, sr().split()))\n\nMOD = 10 ** 9 + 7\nN, K = lr()\nM = int(N**.5)\n\n# M+1\u4ee5\u4e0a\u3067\u3001N\u3092\u5272\u308b\u3068x\u306b\u306a\u308b\u3082\u306e\nupper_cnt = np.zeros(M+1, dtype=np.int64) # 1-indexed\nA = np.arange(M+1, dtype=np.int64)\nupper_cnt[1:] = N // A[1:] - np.maximum(M, N // (A[1:]+1)) # M\u306e\u6642\u306flower\u3067\u6570\u3048\u308b\u306e\u30670\u306b\n\n# \u6841DP\nlower = np.zeros(M+1, dtype=np.int64) # 1-indexed\nupper = np.zeros(M+1, dtype=np.int64)\n#\u6700\u521d\u306f\u5236\u9650\u306a\u3057\u306a\u306e\u30671\u3092\u7f6e\u3044\u3066\u304a\u304f\nlower[1] = 1\nfor i in range(K):\n    prev_lower = lower.copy()\n    prev_upper = upper.copy()\n    lower_cum = prev_lower.cumsum() % MOD\n    upper_cum = prev_upper.cumsum() % MOD\n    # lower \u3068 upper \u304b\u3089 lower \u3078\n    lower = np.zeros(M+1, dtype=np.int64)\n    lower[1:] += (lower_cum[-1] + upper_cum[-1])\n    lower[1:] -= upper_cum[:-1] # \u5927\u304d\u3059\u304e\u308b\u5024\u3092\u5f15\u304f\n    # upper \u304b\u3089 upper \u306f\u306a\u3057\n    # lower \u304b\u3089 upper \u3078\n    upper = lower_cum * upper_cnt\n    lower %= MOD; upper %= MOD\n\nanswer = (lower[1:].sum() + upper[1:].sum()) % MOD\nprint(answer)\n"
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
