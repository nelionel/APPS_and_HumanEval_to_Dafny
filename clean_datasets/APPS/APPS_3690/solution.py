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
        _SRC = "used = [0] * 121\nh, m, s, t1, t2 = map(int, input().split())\nh %= 12\nt1 %= 12\nt2 %= 12\nt1 *= 5\nt2 *= 5\nused[h * 5] = 1\nused[h * 5 + 60] = 1\nused[m] = 1\nused[m + 60] = 1\nused[s] = 1\nused[s + 60] = 1\nif t1 > t2:\n    t1, t2 = t2, t1\nt3 = t1 + 60\nif sum(used[t1:t2]) == 0 or sum(used[t2:t3]) == 0:\n    print(\"YES\")\nelse:\n    print(\"NO\")"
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
