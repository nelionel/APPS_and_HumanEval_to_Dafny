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
        _SRC = "mod = 1000000007\neps = 10**-9\ninf = 10**9\n\n\ndef main():\n    import sys\n    input = sys.stdin.readline\n\n    class Bit:\n        def __init__(self, n):\n            self.size = n\n            self.tree = [0] * (n + 1)\n\n        def sum(self, i):\n            s = 0\n            while i > 0:\n                s += self.tree[i]\n                i -= i & -i\n            return s\n\n        def add(self, i, x):\n            while i <= self.size:\n                self.tree[i] += x\n                i += i & -i\n\n        def lower_bound(self, w):\n            if w <= 0:\n                return 0\n            x = 0\n            k = 1 << (self.size.bit_length() - 1)\n            while k:\n                if x + k <= self.size and self.tree[x + k] < w:\n                    w -= self.tree[x + k]\n                    x += k\n                k >>= 1\n            return x + 1\n\n    N = int(input())\n    A = list(map(int, input().split()))\n\n    adj = [[] for _ in range(N+1)]\n\n    AA = sorted(list(set(A)))\n    a2i = {a:i for i, a in enumerate(AA)}\n\n    AI = [[] for _ in range(len(AA))]\n    for i, a in enumerate(A):\n        ii = a2i[a]\n        AI[ii].append(i+1)\n    bit_high = Bit(N)\n    for i_list in AI:\n        for i in i_list:\n            bit_high.add(i, 1)\n        for i in i_list:\n            val = bit_high.sum(i)\n            il = bit_high.lower_bound(val - 1)\n            ir = bit_high.lower_bound(val + 1)\n            if il > 0:\n                adj[il].append(i)\n            if ir <= N:\n                adj[i].append(ir)\n\n    bit_low = Bit(N)\n    AI.reverse()\n    for i_list in AI:\n        for i in i_list:\n            bit_low.add(i, 1)\n        for i in i_list:\n            val = bit_low.sum(i)\n            il = bit_low.lower_bound(val - 1)\n            ir = bit_low.lower_bound(val + 1)\n            if il > 0:\n                adj[il].append(i)\n            if ir <= N:\n                adj[i].append(ir)\n\n    dp = [inf] * (N+1)\n    dp[1] = 0\n    for i in range(1, N+1):\n        for j in adj[i]:\n            dp[j] = min(dp[j], dp[i] + 1)\n    print(dp[N])\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
