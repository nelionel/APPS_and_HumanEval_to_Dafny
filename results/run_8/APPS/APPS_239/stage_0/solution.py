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
        _SRC = "import math\nn, m = list(map(int, input().split()))\nif n == 0 : \n    print(0, 1)\n    print(0, m)\n    print(0, 0)\n    print(0, m - 1)\nelif m == 0 : \n    print(1, 0)\n    print(n, 0)\n    print(0, 0)\n    print(n - 1, 0)\nelse :\n    l = math.sqrt((n - 1) ** 2 + m ** 2) + math.sqrt(n ** 2 + m ** 2) + math.sqrt(n ** 2 + (m - 1) ** 2)\n    l1 = max(m, n) + math.sqrt(n * n + m * m) * 2\n    l2 = math.sqrt(n ** 2 + m ** 2) + math.sqrt((n - 1) ** 2 + m ** 2) * 2\n    l3 = math.sqrt(n ** 2 + m ** 2) + math.sqrt((m - 1) ** 2 + n ** 2) * 2\n    ans = max(l, l1, l2, l3)\n    if l == ans :\n        print(1, 0)\n        print(n, m)\n        print(0, 0)\n        print(n, m - 1)\n    elif l1 == ans :\n        if n > m :\n            print(n, m)\n            print(0, 0)\n            print(n, 0)\n            print(0, m)\n        else :\n            print(n, m)\n            print(0, 0)\n            print(0, m)\n            print(n, 0)\n    elif l2 == ans :\n        print(1, 0)\n        print(n, m)\n        print(0, 0)\n        print(n - 1, m)\n    else :\n        print(0, 1)\n        print(n, m)\n        print(0, 0)\n        print(n, m - 1)\n"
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
