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
        _SRC = "t = int(input())\n\np2 = [1]\nfor i in range(40):\n    p2.append(2 * p2[-1])\n\nff = 'FastestFinger'\na = 'Ashishgup'\n\n\ndef prime(p):\n    for i in range(3, min(4 * 10 ** 4,p), 2):\n        if p % i == 0:\n            return False\n    return True\n\nfor i in range(t):\n    n = int(input())\n    if n == 1:\n        print(ff)\n    elif n == 2:\n        print(a)\n    elif n in p2:\n        print(ff)\n    elif (n % 4 != 2):\n        print(a)\n    else:\n        testp = n//2\n\n        if prime(testp):\n            print(ff)\n        else:\n            print(a)\n        \n"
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
