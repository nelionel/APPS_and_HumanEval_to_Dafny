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
        _SRC = "def main():\n    n = int(input())\n    a = [input() for i in range(n)]\n    \n    result = 0\n    for i in range(26):\n        for j in range(i + 1, 26):\n            t = 0\n            ci = chr(i + ord('a'))\n            cj = chr(j + ord('a'))\n            for s in a:\n                if s.count(ci) + s.count(cj) == len(s):\n                    t += len(s)\n            result = max(result, t)\n    \n    print(result)\n    \n    \n    \nmain()"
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
