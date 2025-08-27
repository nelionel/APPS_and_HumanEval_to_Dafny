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
        _SRC = "MOD = 10**9 + 7\n\ns = str(input())\n\ndp0 = [0] * (len(s)+1)\ndp1 = [0] * (len(s)+1)\ndp0[0] = 1\n\nfor i in range(1,len(s)+1):\n    if s[i-1] == \"0\":\n        dp0[i] = dp0[i-1]\n        dp1[i] = dp1[i-1] * 3\n    else:\n        dp0[i] = dp0[i-1] * 2\n        dp1[i] = dp0[i-1] + dp1[i-1] * 3\n    dp0[i] %= MOD\n    dp1[i] %= MOD\n\nanswer = dp0[-1] + dp1[-1]\nif answer >= MOD:\n    answer -= MOD\nprint(answer)\n"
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
