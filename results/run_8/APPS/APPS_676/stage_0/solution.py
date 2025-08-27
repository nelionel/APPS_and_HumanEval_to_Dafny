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
        _SRC = "n = int(input())\na = []\nfor i in range(n):\n    a.append(int(input()))\na = sorted(a)\n#print(a)\nif n == 0:\n    print('YES')\n    print(1)\n    print(1)\n    print(3)\n    print(3)\nelif n == 1:\n    print('YES')\n    print(a[0])\n    print(3 * a[0])\n    print(3 * a[0])\nelif n == 2:\n    if a[0] * 3 >= a[1]:\n        print('YES')\n        print(a[0] * 3)\n        print(a[0] * 4 - a[1])\n    elif a[1] % 3 == 0 and a[1] // 3 <= a[0]:\n        print('YES')\n        print(a[1] // 3)\n        print(a[1] + a[1] // 3 - a[0])\n    elif (a[0] + a[1]) % 4 == 0 and (a[0] + a[1]) // 4 <= a[0]:\n        print('YES')\n        print((a[0] + a[1]) // 4)\n        print(3 * ((a[0] + a[1]) // 4))\n    else:\n        print('NO')\nelif n == 3:\n    if a[0] * 3 >= a[2] and 4 * a[0] == a[1] + a[2]:\n        print('YES')\n        print(a[0] * 3)\n    elif a[2] % 3 == 0 and a[2] // 3 <= a[0] and a[2] + a[2] // 3 == a[0] + a[1]:\n        print('YES')\n        print(a[2] // 3)\n    elif a[2] == a[0] * 3:\n        print('YES')\n        print(4 * a[0] - a[1])\n    else:\n        print('NO')\nelif n == 4:\n    if a[3] == 3 * a[0] and a[0] + a[3] == a[1] + a[2]:\n        print('YES')\n    else:\n        print('NO')"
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
