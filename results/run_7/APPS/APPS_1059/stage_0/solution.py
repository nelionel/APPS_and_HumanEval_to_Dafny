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
        _SRC = "def main():\n    n = int(input())\n    for i in range(1, n):\n        if n % i == 0:\n            if i < 5 or n // i < 5:\n                continue\n            vowels = \"aeiou\"\n            ind = 0\n            ans = \"\"\n            for j in range(n // i):\n                for k in range(i):\n                    ans += vowels[(j + k) % 5]\n            print(ans)\n            return 0\n    print(-1)\n    return 0\n\nmain()"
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
