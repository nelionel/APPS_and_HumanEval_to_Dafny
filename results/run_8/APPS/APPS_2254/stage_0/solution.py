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
        _SRC = "#!/usr/bin/env python3\nimport sys\n\ndef rint():\n    return list(map(int, sys.stdin.readline().split()))\n#lines = stdin.readlines()\n\ndef get_num1(i):\n    cnt = 0\n    while i:\n        if i%2:\n            cnt +=1\n        i //=2\n    return cnt\n\nn = int(input())\n\na = list(rint())\n\nb = [get_num1(aa) for aa in a]\n\nans = 0\n#S0[i] : 1 if sum of 1s in ragne (0, i) is odd, else 0\nS0 = [0]*n\nS0[0] = b[0]%2\nfor i in range(1, n):\n    S0[i] = (S0[i-1] + b[i])%2\n\n#total even pairs in (0, n)\neven_cnt = S0.count(0)\n\nans = even_cnt\n\n# check total even pairs in (i, n)\nfor i in range(1, n):\n    if b[i-1] %2:\n        even_cnt = n - i - even_cnt\n    else:\n        even_cnt -= 1\n    ans += even_cnt\n\nfor i in range(n):\n    max_value = 0\n    sum_value = 0\n    for j in range(1, 62):\n        if i + j > n:\n            break\n        sum_value += b[i+j-1]\n        max_value = max(max_value, b[i+j-1])\n        if 2 * max_value > sum_value and sum_value%2 == 0:\n            ans -= 1\n\nprint(ans)\n"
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
