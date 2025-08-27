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
        _SRC = "\n        \ndef main():\n    f= [1]\n    for i in range(1,1000002):\n        f.append((f[-1] * i)%1000000007)\n    \n    n = int(input())\n    a = sorted(int(x) for x in input().split())\n    sol = 0\n    j = 0\n    s = 1\n    sq = 1\n    for i in range(n - 1):\n        sq = sq * (n - i) % 1000000007\n        if a[i] != a[i + 1]:\n            sol += a[i] * (i - j + 1) * f[n - j - 1] * s\n            j = i + 1\n            s = sq\n\n    print(sol % 1000000007)\n            \n        \ndef __starting_point():\n    main()\n__starting_point()"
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
