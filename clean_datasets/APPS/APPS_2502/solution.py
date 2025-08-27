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
        _SRC = "import sys\ninput = sys.stdin.readline\nsys.setrecursionlimit(10 ** 7)\n\nimport numpy as np\n\n# \u9069\u5f53\u306a\u7d20\u6570\u3068\u539f\u59cb\u6839\u3067rolling hash\nMOD = 10 ** 9 + 993\nbase = 123450\n\nS = np.array([ord(x) for x in input().rstrip()],dtype=np.int64)\nT = np.array([ord(x) for x in input().rstrip()],dtype=np.int64)\n\n# S\u306e\u65b9\u304c\u9577\u304f\u3059\u308b\nLS = len(S)\nLT = len(T)\nn = (LT + (-LT) % LS) // LS\nS = np.concatenate([S]*(n+1))\nS = S[:LS+LT]\n\ndef cumprod(arr):\n    L = len(arr); Lsq = int(L**.5+1)\n    arr = np.resize(arr,Lsq**2); arr = arr.reshape(Lsq,Lsq)\n    for n in range(1,Lsq):\n        arr[:,n] *= arr[:,n-1]; arr[:,n] %= MOD\n    for n in range(1,Lsq):\n        arr[n] *= arr[n-1,-1]; arr[n] %= MOD\n    return arr.ravel()[:L]\n\nbase_inv = pow(base,MOD-2,MOD)\nx = np.full(LS+LT,base,dtype=np.int64)\nx[0] = 1\npower = cumprod(x)\nx = np.full(LS+LT,base_inv,dtype=np.int64)\nx[0] = 1\npower_inv = cumprod(x)\n\ndef to_rolling_hash(S):\n    return (S * power[:len(S)] % MOD).cumsum() % MOD\n\nS_hash = to_rolling_hash(S)\nT_hash = to_rolling_hash(T)[-1] # \u6587\u5b57\u5217\u5168\u4f53\n\nS_hash_LT = S_hash[LT-1:]\nS_hash_LT[1:] -= S_hash.copy()[:LS]\nS_hash_LT %= MOD\nS_hash_LT *= power_inv[:LS+1]\nS_hash_LT %= MOD\n\nINF = 10 ** 18\nvisited = [False] * LS\ndist = [INF] * LS # \u64cd\u4f5c\u7d42\u4e86\u4f4d\u7f6e\u304b\u3089\u306e\u8ddd\u96e2\n\nq = np.where(S_hash_LT[:LS] != T_hash)[0].tolist()\n\nd = 0\nwhile q:\n    qq = []\n    for x in q:\n        if dist[x] == INF:\n            dist[x] = d\n            qq.append((x-LT)%LS)\n    d += 1\n    q = qq\n\nanswer = max(dist)\nif answer >= INF:\n    answer = -1\n\nprint(answer)"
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
