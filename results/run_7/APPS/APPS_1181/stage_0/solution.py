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
        _SRC = "def median(a):\n    if len(a) == 0:\n        return 0\n    if len(a) % 2 == 1:\n        return a[len(a) // 2]\n    else:\n        return (a[len(a) // 2] + a[(len(a) // 2) - 1]) // 2\n\n\ndef profit(a, old_val):\n    a.sort()\n    med = median(a)\n    sum_old = 0\n    sum_new = 0\n    for i in a:\n        sum_old += abs(i - old_val)\n        sum_new += abs(i - med)\n    return sum_old - sum_new\n\nn, m = [int(c) for c in input().split()]\npages = [int(c) for c in input().split()]\n\ncount = {pages[0]: []}\ncurrent_page_switches = 0\n\nfor i in range(1, len(pages)):\n    cur_i = pages[i]\n    prev_i = pages[i - 1]\n    if not(cur_i in count):\n        count[cur_i] = []\n\n    if cur_i != prev_i:\n        count[cur_i].append(prev_i)\n        count[prev_i].append(cur_i)\n        current_page_switches += abs(cur_i - prev_i)\n\nmax_profit = 0\n\nfor i in count:\n    if len(count[i]) > 0:\n        tmp = profit(count[i], i)\n        if tmp > max_profit:\n            max_profit = tmp\n\n\nprint(current_page_switches - max_profit)\n\n"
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
