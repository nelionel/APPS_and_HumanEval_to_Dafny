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
        _SRC = "\n#taken from https://stackoverflow.com/questions/30698441/optimal-way-to-find-sums-of-all-contiguous-sub-arrays-max-difference\ndef max_sums(d):\n    stack = [(-1, float('inf'))]\n    sum_ = 0\n    for i, x in enumerate(d):\n        while x > stack[-1][1]:\n            prev_i, prev_x = stack.pop()\n            prev_prev_i, prev_prev_x = stack[-1]\n            sum_ += prev_x * (i - prev_i) * (prev_i - prev_prev_i)\n        stack.append((i, x))\n    while len(stack) > 1:\n        prev_i, prev_x = stack.pop()\n        prev_prev_i, prev_prev_x = stack[-1]\n        sum_ += prev_x * (len(d) - prev_i) * (prev_i - prev_prev_i)\n    return sum_\n\ndef max_differences_sum(d):\n    return max_sums(d) + max_sums([-x for x in d])\n\nn=int(input())\nl=list(map(int,input().split()))\nprint(max_differences_sum(l))"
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
