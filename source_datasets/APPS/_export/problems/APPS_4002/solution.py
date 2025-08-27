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
        _SRC = "import sys\ninput = sys.stdin.readline\n\ndef main():\n    n, m, k = map(int, input().split())\n    half = m // 2\n    se_s = []\n    for i in range(n):\n        lst = list(map(int, input().split()))\n        lst.sort(reverse = True)\n        total_sub = sum(lst[:half])\n        dp = [[0 for _ in range(k)] for _ in range(half + 1)]\n        for num2 in lst:\n            for i in range(half, 0, -1):\n                for num in dp[i - 1]:\n                    pos = (num + num2) % k\n                    dp[i][pos] = max(dp[i][pos], num + num2)\n        se_s.append(set(dp[-1]))\n    \n    ans = 0\n    ans_sub = set([0])\n    for se in se_s:\n        se_tmp = set()\n        for num in se:\n            for num2 in ans_sub:\n                se_tmp.add(num + num2)\n                if (num + num2) % k == 0:\n                    ans = max(ans, num + num2)\n        tmp = [0 for _ in range(k)]\n        for num in se_tmp:\n            tmp[num % k] = max(tmp[num % k], num)\n        ans_sub = set(tmp)\n        \n    print(ans)\n                \n    \nmain()"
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
