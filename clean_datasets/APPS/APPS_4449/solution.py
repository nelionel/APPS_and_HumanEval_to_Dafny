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
        _SRC = "for _ in range(int(input())):\n    n = int(input())\n    A = list(map(int, input().split()))\n    B = {}\n    for i in A:\n        if i not in B:\n            B[i] = 0\n        B[i] += 1\n    ans = 'YES'\n    J = []\n    for i in B:\n        if B[i] % 2:\n            ans = 'NO'\n            break\n        else:\n            for _ in range(B[i] // 2):\n                J.append(i)\n    if ans == 'YES':\n        J.sort()\n        s = set()\n        for i in range(n):\n            s.add(J[i] * J[-i-1])\n        if len(s) != 1:\n            ans = 'NO'\n    print(ans)"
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
