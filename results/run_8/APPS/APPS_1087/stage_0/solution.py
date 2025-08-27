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
        _SRC = "import sys\nreadline = sys.stdin.readline\nMAX_DIGIT = 40\n\ndef main():\n    N, K = map(int, readline().rstrip().split())\n    K_bin = bin(K)[2:].zfill(MAX_DIGIT)\n    A = list(map(int, readline().rstrip().split()))\n    A = [bin(a)[2:].zfill(MAX_DIGIT) for a in A]\n    dp = [[-1] * 2 for _ in range(MAX_DIGIT+1)]\n    # dp[i][j=0,1] = f, \u4e0a\u304b\u3089i\u6841\u307e\u3067\u6c7a\u3081\u3066\u3001j=0: \u4eca\u306e\u3068\u3053\u308dk\u3068\u4e00\u81f4, j=1: k\u672a\u6e80\u304c\u78ba\u5b9a\n\n    dp[0][0] = 0\n    mul = 2 ** (MAX_DIGIT - 1)\n    for d in range(MAX_DIGIT):\n        cnt = len([1 for a in A if a[d] == '1'])  # A\u3067\u5143\u3005d\u6841\u76ee\u306b\u30d3\u30c3\u30c8\u304c\u7acb\u3063\u3066\u3044\u308b\u3082\u306e\u306e\u500b\u6570\n        gain0 = cnt * mul\n        gain1 = (N - cnt) * mul\n\n        # k\u672a\u6e80\u304c\u78ba\u5b9a -> k\u672a\u6e80\u304c\u78ba\u5b9a\n        if dp[d][1] != -1:\n            # d\u6841\u76ee\u3067k\u672a\u6e80\u304c\u78ba\u5b9a\u3057\u3066\u3044\u308b\u306e\u3067\u3001d+1\u6841\u76ee\u3067\u306f0\u3067\u30821\u3067\u3082\u81ea\u7531\u306b\u5927\u304d\u3044\u65b9\u3092\u9078\u3079\u308b\n            dp[d+1][1] = max(dp[d+1][1], dp[d][1] + max(gain0, gain1))\n        \n        # \u4eca\u306e\u3068\u3053\u308dk\u3068\u4e00\u81f4 -> k\u672a\u6e80\u304c\u78ba\u5b9a\n        if dp[d][0] != -1:\n            # K\u306ed\u6841\u76ee\u304c1\u3060\u3063\u305f\u3089\u3001X\u306ed\u6841\u76ee\u306f0\u306b\u3059\u308b\n            if K_bin[d] == '1':\n                dp[d+1][1] = max(dp[d+1][1], dp[d][0] + gain0) \n\n        # \u4eca\u306e\u3068\u3053\u308dk\u3068\u4e00\u81f4 -> \u4eca\u306e\u3068\u3053\u308dk\u3068\u4e00\u81f4\n        if dp[d][0] != -1:\n            # K\u306ed\u6841\u76ee\u3068\u5408\u308f\u305b\u308b\n            if K_bin[d] == '1':\n                dp[d+1][0] = max(dp[d+1][0], dp[d][0] + gain1)\n            else:\n                dp[d+1][0] = max(dp[d+1][0], dp[d][0] + gain0)\n        \n        mul //= 2\n    \n    print(max(dp[MAX_DIGIT]))\n\n\ndef __starting_point():\n    main()\n__starting_point()"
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
