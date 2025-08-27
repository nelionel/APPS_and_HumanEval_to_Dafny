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
        _SRC = "# -*- coding: utf-8 -*-\n\"\"\"\nCreated on Sun Apr  2 22:42:34 2017\n\n@author: Sean38\n\"\"\"\n\nn = int(input().rstrip())\ns = input()\na = [int(ch) for ch in s.split()]\na = a[0:n]\na.sort()\n\ndef check_num(p, i):\n\n    # i = ap + b(p+1)\n    # min(a+b) <=> max(b)\n    # b(p+1) <= i\n    # b == i (mod p)\n    max_b = (i // (p + 1))\n    b = i % p + ((max_b - i % p) // p) * p\n    # cur = a + b\n    cur = (i - b) // p\n\n    #print(cur - b, b, p)\n    if b < 0:\n        return None\n    return cur\n\ndef sets_num(p):\n    \n    total = 0\n    for i in a:\n        if check_num(p, i):\n            total += check_num(p, i)\n        else:\n            return None\n    return total\n\nfor div_sets in range(1, a[0] + 1):\n    p, q = divmod(a[0], div_sets)\n    if (q == 0):\n        if sets_num(p):\n            print(sets_num(p))\n            break\n        if (p > 0) and sets_num(p - 1):\n            print(sets_num(p - 1))\n            break\n    else:\n        if sets_num(p):\n            print(sets_num(p))\n            break"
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
