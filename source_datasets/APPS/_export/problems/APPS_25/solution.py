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
        _SRC = "#!/usr/bin/env python3\n\ndef main():\n    import sys\n\n    readln = sys.stdin.readline\n    try:\n        while True:\n            n, k = list(map(int, input().split()))\n            a = [['0'] * n for i in range(n)]\n            i = j = 0\n            while k > 0:\n                if i == j:\n                    a[i][j] = '1'\n                    k -= 1\n                    j += 1\n                elif k >= 2:\n                    a[i][j] = a[j][i] = '1'\n                    k -= 2\n                    j += 1\n                elif i != n - 1:\n                    a[i + 1][i + 1] = '1'\n                    k = 0\n                else:\n                    assert a[i][i] == '1'\n                    a[i][i] = '0'\n                    a[i][j] = a[j][i] = '1'\n                    k = 0\n\n                if j == n:\n                    i += 1\n                    if i == n and k > 0:\n                        print(-1)\n                        break\n                    j = i\n            else:\n                for row in a:\n                    print(' '.join(row))\n\n    except EOFError:\n        pass\n\nmain()\n"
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
