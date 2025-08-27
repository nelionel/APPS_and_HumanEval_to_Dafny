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
        _SRC = "import sys\ndef input(): return sys.stdin.readline().rstrip()\ndef ii(): return int(input())\ndef mi(): return map(int, input().split())\ndef li(): return list(mi())\n\nclass Combination():\n    def __init__(self, n, mod=10**9+7):\n        self.mod = mod\n        self.fac = [1]*(n+1)\n        for i in range(1,n+1):\n            self.fac[i] = self.fac[i-1] * i % self.mod\n        self.invfac = [1]*(n+1)\n        self.invfac[n] = pow(self.fac[n], self.mod - 2, self.mod)\n        for i in range(n-1, 0, -1):\n            self.invfac[i] = self.invfac[i+1] * (i+1) % self.mod\n\n    def combination(self, n, r):\n        return self.fac[n] * self.invfac[r] % self.mod * self.invfac[n-r] % self.mod\n\n    def permutation(self, n, r):\n        return self.factorial(n) * self.invfactorial(n-r) % self.mod\n\n    def factorial(self, i):\n        return self.fac[i]\n\n    def invfactorial(self, i):\n        return self.invfac[i]\n\n\ndef main():\n    n, k = mi()\n    mod = 10**9 +7\n    c = Combination(n)\n    for i in range(k):\n        if n-k < i:\n            print(0)\n            continue\n        tmp = c.combination(n-k+1, i+1)\n        tmp *= c.combination(k-1, i)\n        tmp %= mod\n        print(tmp)\n\n\n\ndef __starting_point():\n    main()\n__starting_point()"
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
