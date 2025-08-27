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
        _SRC = "import sys\n\ndef solve():\n    n, = rv()\n    a, = rl(1)\n    for i in range(min(10, n - 1)):\n        for j in range(max(i + 1, n - 10), n):\n            if a[i] != a[j]:\n                a[i], a[j] = a[j], a[i]\n                if notsorted(a):\n                    print(i + 1, j + 1)\n                    return\n                a[i], a[j] = a[j], a[i]\n    count = 0\n    for i in range(n - 1):\n        if a[i] != a[i + 1]:\n            a[i], a[i + 1] = a[i + 1], a[i]\n            if notsorted(a):\n                print(i + 1, i + 2)\n                return\n            a[i], a[i + 1] = a[i + 1], a[i]\n            count += 1\n        if count == 100: break\n    print(-1)\n\ndef notsorted(a):\n    first, second = True, True\n    for i in range(len(a) - 1):\n        if a[i] > a[i + 1]:\n            first = False\n            break\n    for i in range(len(a) - 1):\n        if a[i] < a[i + 1]:\n            second = False\n            break\n    return True if not first and not second else False\n\n\n\ndef prt(l): return print(''.join(l))\ndef rv(): return map(int, input().split())\ndef rl(n): return [list(map(int, input().split())) for _ in range(n)]\nif sys.hexversion == 50594544 : sys.stdin = open(\"test.txt\")\nsolve()"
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
