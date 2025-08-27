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
        _SRC = "import sys\ninput = sys.stdin.readline\nimport numpy as np\n\nN,MOD = list(map(int,input().split()))\n\n\"\"\"\n\u4f59\u4e8b\u8c61\u3092\u8abf\u3079\u308b\u3002\u5305\u9664\u306e\u539f\u7406\u3092\u4f7f\u3046\u3002\nA[n] = \uff081,2,...,n\uff09\u304c1\u676f\u4ee5\u4e0b\u3001\u4ed6\u306f\u4f55\u3067\u3082\u826f\u3044\nB[n,l] : (1,2,...,n) \u3092l\u30b0\u30eb\u30fc\u30d7\u306b\u5206\u3051\u308b\u65b9\u6cd5\u306e\u500b\u6570\nA[n]\n\u30fb0\u676f\u306e\u30b0\u30eb\u30fc\u30d7\u3042\u308a\n\u30fb\u306a\u3057\n\"\"\"\n\nB = np.zeros((N+1,N+1), dtype=np.int64)\nB[0,0] = 1\nfor n in range(1,N+1):\n    # 1\u756a\u3092\u5358\u72ec\u3067\u4f7f\u3046\n    B[n,1:] = B[n-1,:-1]\n    # 1\u756a\u3092\u3069\u3053\u304b\u306b\u6df7\u305c\u3066\u3082\u3089\u3046\n    B[n,1:] += B[n-1,1:] * np.arange(1,N+1) % MOD\n    B[n] %= MOD\n\n# 2^{kl}\npow_2 = np.ones((N+1,N+1), dtype=np.int64)\nfor n in range(1,N+1):\n    pow_2[1,n] = 2 * pow_2[1,n-1] % MOD\nfor n in range(2,N+1):\n    pow_2[n] = pow_2[n-1] * pow_2[1] % MOD\n\nA = np.zeros(N+1, dtype=np.int64)\nfor n in range(N+1):\n    A[n] = (pow(2,pow(2,N-n,MOD-1),MOD) * B[n,1:] % MOD * (pow_2[N-n,1:] + pow_2[N-n,:-1] * np.arange(1,N+1) % MOD) % MOD).sum() % MOD\n\ncomb = np.zeros((N+1,N+1),dtype = np.int64)\ncomb[:,0] = 1\nfor n in range(1,N+1):\n    comb[n,1:] = (comb[n-1,1:] + comb[n-1,:-1]) % MOD\n\nA[::2] *= (-1)\nA *= comb[N]\nA %= MOD\nanswer = pow(2,pow(2,N,MOD-1),MOD) - A.sum()\nanswer %= MOD\nprint(answer)\n\n"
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
