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
        _SRC = "# -*- coding: utf-8 -*-\n\n\ndef solve():\n    mod = 10**9 + 7\n    n, m = map(int, input().split())\n    p = input()\n    if m == 0:\n        return powmod(n)\n    delta = len(p) - 1\n    ys = map(int, input().split())\n    answer = 1\n    tail = 0\n    for y in ys:\n        if y > tail:\n            answer *= powmod(y - tail - 1)\n            answer %= mod\n        elif not is_consistent(p, tail - y + 1):\n            return 0\n        tail = y + delta\n    answer *= powmod(n - tail)\n    return answer % mod\n\nok_set = set()\ndef is_consistent(p, margin):\n    nonlocal ok_set\n    if margin in ok_set:\n        return True\n    elif p[:margin] == p[-margin:]:\n        ok_set.add(margin)\n        return True\n    else:\n        return False\n\ndef powmod(p):\n    mod = 10**9 + 7\n    pbin = bin(p)[2:][-1::-1]\n    result = 26 if pbin[0] == '1' else 1\n    tmp = 26\n    for bit in pbin[1:]:\n        tmp *= tmp\n        tmp %= mod\n        if bit == '1':\n            result *= tmp\n            result %= mod\n    return result\n\nprint(solve())"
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
