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
        _SRC = "n, k = list(map(int, input().split()))\na = list(map(int, input().split()))\nmask = list(map(int, input().split()))\n\nresult = sum(a[i] if mask[i] == 1 else 0 for i in range(n))\n\nh = [a[i] if mask[i] == 0 else 0 for i in range(len(a))]\nbest_awake = sum(h[:k])\ncurr = best_awake\nfor j in range(k, n):\n    curr += h[j]\n    curr -= h[j - k]\n    best_awake = max(best_awake, curr)\nprint(result + best_awake)\n"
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
