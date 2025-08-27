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
        _SRC = "def sum_first(di):\n    return di * (di + 1) // 2\n\n\nn, x = list(map(int, input().split()))\nn *= 2\nd = tuple(map(int, input().split())) * 2\nans = 0\ni = 0\nj = 0\ncur_ans = 0\ntotal_days = 0\nwhile j <= n:\n    if total_days < x:\n        if j == n:\n            break\n        cur_ans += sum_first(d[j])\n        total_days += d[j]\n        j += 1\n    else:\n        ans = max(ans, cur_ans - sum_first(total_days - x))\n        cur_ans -= sum_first(d[i])\n        total_days -= d[i]\n        i += 1\nprint(ans)\n"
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
