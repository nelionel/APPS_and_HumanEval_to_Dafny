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
        _SRC = "#!/usr/bin/env python3\n\nn = int(input())\na = [int(x) for x in input().split()]\n\nsorted_a = sorted(a)\ndict_a = {}\nfor x in a:\n    if not x in dict_a:\n        dict_a[x] = 1\n    else:\n        dict_a[x] += 1\n\nsorted_uniq_a = sorted(dict_a.keys())\n\nmax_fib_prefix = [a[0], a[1]]\nfor i in range(0, len(sorted_uniq_a)):\n    for j in range(0, len(sorted_uniq_a)):\n        if i != j or dict_a[sorted_uniq_a[i]] > 1:\n            if sorted_uniq_a[i] + sorted_uniq_a[j] > sorted_uniq_a[-1]:\n                break\n\n            fib_prefix = [sorted_uniq_a[i], sorted_uniq_a[j]]\n            dict_a[sorted_uniq_a[i]] -= 1\n            dict_a[sorted_uniq_a[j]] -= 1\n\n            while True:\n                next_fib = fib_prefix[-1] + fib_prefix[-2]\n                if not next_fib in dict_a or dict_a[next_fib] == 0:\n                    break\n                fib_prefix.append(next_fib)\n                dict_a[next_fib] -= 1\n\n            for x in fib_prefix:\n                dict_a[x] += 1\n\n            if len(fib_prefix) > len(max_fib_prefix):\n                max_fib_prefix = fib_prefix\n\nprint(len(max_fib_prefix))\n"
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
