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
        _SRC = "# You lost the game.\ns = str(input())\nn = len(s)\nA = \"ABCDEFGHIJKLMNOPQRSTUVWXYZ\"\nif n < 26:\n    print(-1)\nelse:\n    for i in range(n-25):\n        ok = 1\n        F = [0 for _ in range(26)]\n        for j in range(26):\n            if s[i:i+26].count(A[j]) > 1:\n                ok = 0\n                break\n            elif s[i:i+26].count(A[j]) == 0:\n                F[j] = 1\n        if ok:\n            break\n    if ok == 0:\n        print(-1)\n    else:\n        j = 0\n        for k in range(n):\n            if s[k] == \"?\":\n                if k >= i and k < i+26:\n                    while F[j] == 0:\n                        j += 1\n                    print(A[j],end=\"\")\n                    F[j] = 0\n                else:\n                    print(\"A\",end=\"\")\n            else:\n                print(s[k],end=\"\")\n            \n"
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
