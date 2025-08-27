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
        _SRC = "from collections import defaultdict\nn = int(input())\ns_dict = defaultdict(int)\nfor i in range(n):\n  s_int = [0] * 26\n  s = list(input())\n  for si in s:\n    s_int[ord(si) - ord('a')] += 1\n  cnt = 0\n  for s_int_i in s_int:\n    cnt *= 10\n    cnt += s_int_i\n  s_dict[cnt] += 1\nans = 0\nfor key in s_dict:\n  ans += s_dict[key] * (s_dict[key] - 1) / 2\nprint(int(ans))"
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
