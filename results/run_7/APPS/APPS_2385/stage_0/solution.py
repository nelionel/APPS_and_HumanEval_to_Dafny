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
        _SRC = "def hoge():\n    import sys\n    input = lambda : sys.stdin.readline().rstrip()\n    sys.setrecursionlimit(max(1000, 10**9))\n\n    from collections import defaultdict\n    n = int(input())\n    ns = defaultdict(set)\n    for _ in range(n-1):\n        u,v = map(int, input().split())\n        ns[u-1].add(v-1)\n        ns[v-1].add(u-1)\n\n\n    M = 10**9+7 # \u51fa\u529b\u306e\u5236\u9650\n    N = n # \u5fc5\u8981\u306a\u30c6\u30fc\u30d6\u30eb\u30b5\u30a4\u30ba\n\n    g1 = [None] * (N+1) # \u5143\u30c6\u30fc\u30d6\u30eb\n    g2 = [None] * (N+1) #\u9006\u5143\u30c6\u30fc\u30d6\u30eb\n    inverse = [None] * (N+1) #\u9006\u5143\u30c6\u30fc\u30d6\u30eb\u8a08\u7b97\u7528\u30c6\u30fc\u30d6\u30eb\n    g1[0] = g1[1] = g2[0] = g2[1] = 1\n    inverse[0], inverse[1] = [0, 1] \n\n    for i in range( 2, N + 1 ):\n        g1[i] = ( g1[i-1] * i ) % M \n        inverse[i] = ( -inverse[M % i] * (M//i) ) % M # ai+b==0 mod M <=> i==-b*a^(-1) <=> i^(-1)==-b^(-1)*a\u3088\u308a\n        g2[i] = (g2[i-1] * inverse[i]) % M \n\n\n    ans = {}\n    prevs = {}\n    out = [None] * n\n    def sub(i, j, prev):\n        prevs[i,j] = prev\n        if (i,j) in ans:\n            return ans[i,j]\n        if len(ns[j])==1 and i in ns[j]:\n            ans[i,j] = (1, 1)\n            return (1, 1)\n\n        count = 1\n        sum_size = 0\n        for k in ns[j]:\n            if k==i:\n                continue\n            val, size = sub(j, k, i)\n            count = (count * val) % M\n            count = (count * g2[size]) % M\n            sum_size += size\n        count = (count * g1[sum_size]) % M\n        ans[i,j] = (count, sum_size+1)\n        return (count, sum_size+1)\n\n    def sub2(i, j, q):\n        for k in ns[j]:\n            if k==i:\n                continue\n            if (k, j) in ans:\n                continue\n            tmp_count, tmp_size = ans[j, k]\n            total_count, total_size = ans[prevs[j, k], j]\n            prev_count, prev_size = ans[j, i]\n            new_size = total_size - tmp_size + prev_size\n            new_count = (total_count * g2[total_size-1] * g1[new_size-1]) % M\n            new_count = (new_count * prev_count * pow(tmp_count, M-2, M)) % M\n            new_count = (new_count * g2[prev_size] * g1[tmp_size]) % M\n            ans[k, j] = (new_count, new_size)\n            val = tmp_count\n            val = (val * new_count * g1[new_size+tmp_size-1] * g2[tmp_size-1] * g2[new_size]) % M\n            out[k] = val\n            q.appendleft((j, k))\n#             sub2(j, k)\n    #         print(\"total: \", total_count, total_size)\n    #         print(\"tmp: \", tmp_count, tmp_size)\n    #         print(\"prev: \", prev_count, prev_size)\n    #         new_count = total_count / g1[total_size-1] * g1[new_size-1] * prev_count / tmp_count / g1[prev_size] * g1[tmp_size]\n    #         print(new_count)\n    #         print(\"\")\n\n    # 0\u3092\u59cb\u70b9\u3068\u3057\u3066\u6728DP\n    sub(-1, 0, None)\n\n    ans[0, -1] = (1,0)\n\n    # \u9006\u5411\u304d\u3092\u6c42\u3081\u308b\n    from queue import deque\n    q = deque()\n    q.appendleft((-1, 0))\n    while q:\n        u, v = q.pop()\n        sub2(u, v, q)\n    \n    u = 0\n    count = 1\n    sum_size = 0\n    for k in ns[u]:\n        val, size = ans[u, k] # sub(u, k, None)\n        count = (count * val) % M\n        count = (count * g2[size]) % M\n        sum_size += size\n    count = (count * g1[sum_size]) % M\n    out[0] = count\n    return out\nout = hoge()\nprint(\"\\n\".join(map(str, out)))"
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
