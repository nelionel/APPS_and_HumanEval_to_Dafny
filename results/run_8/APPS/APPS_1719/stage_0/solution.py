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
        _SRC = "n = int(input())\nmod = 10**9+7\na = []\nl = [\"A\",\"C\",\"G\",\"T\"]\nban = [\"AAGC\",\"CAGC\",\"GAGC\",\"TAGC\",\"AGCA\",\"AGCC\",\"AGCG\",\"AGCT\",\"AGAC\",\"CGAC\",\"GGAC\",\"TGAC\",\"GACA\",\"GACC\",\"GACG\",\"GACT\",\"AACG\",\"CACG\",\"GACG\",\"TACG\",\"ACGA\",\"ACGC\",\"ACGG\",\"ACGT\",\"ATGC\",\"ACGC\",\"AGGC\",\"AGTC\",\"AGGC\",\"AGAC\"]\nfor i in l:\n    for j in l:\n        for k in l:\n            a.append(i+j+k)\ndp = [[0]*64 for _ in range(n+1)]\nfor i in range(64):\n    if (a[i]==\"AGC\" or a[i]==\"ACG\" or a[i]==\"GAC\"):\n        continue\n    dp[3][i] = 1\nfor i in range(4,n+1):\n    for j in range(64):\n        for k in l:\n            b = a[j]+k\n            if b in ban:\n                continue\n            else:\n                dp[i][a.index(b[1:])] += dp[i-1][j]\n                dp[i][a.index(b[1:])] %= mod\nprint((sum(dp[-1])%mod))\n        \n"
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
