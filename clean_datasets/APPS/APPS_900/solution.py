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
        _SRC = "def main():\n  S = str(input())\n \n  ans = [0] * 13\n  ans[0] = 1\n  MOD = 10**9 + 7\n\n  for i in S:\n      dp = [0] * 13\n      for j in range(13):\n          dp[(j * 10) % 13] = ans[j] % MOD\n      dp += dp\n      if i == '?':\n          for j in range(13):\n              ans[j] = sum(dp[j+4:j+14])\n      else:\n          for j in range(13):\n              ans[j] = dp[j + 13 - int(i)]\n\n  print(ans[5] % MOD)\n\ndef __starting_point():\n    main()\n__starting_point()"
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
