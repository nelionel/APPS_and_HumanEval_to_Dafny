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
        _SRC = "import itertools\n\ndef f(n):\n    return n * (n - 1) / 2 + 1 if n % 2 else n * (n - 1) / 2 + n / 2\n\nn, m = list(map(int, input().split()))\ntable = sorted([int(input().split()[1]) for _ in range(m)], reverse = True)\nans = 1\nwhile f(ans) <= n:\n    ans += 1\nans -= 1\nprint(list(itertools.accumulate(table))[min(ans - 1, m - 1)])\n"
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
