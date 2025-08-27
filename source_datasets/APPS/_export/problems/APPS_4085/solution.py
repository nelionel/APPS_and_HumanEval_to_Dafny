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
        _SRC = "for q in range(int(input())):\n    n = int(input())\n    D = list(map(int, input().split()))\n    D.sort()\n    z = D[0] * D[-1]\n    if z == -1:\n        print(-1)\n    else:\n        Dz = set()\n        for i in range(2, int(z ** 0.5) + 1):\n            if z % i == 0:\n                Dz.add(i)\n                Dz.add(z // i)\n        if Dz == set(D):\n            print(z)\n        else:\n            print(-1)"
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
