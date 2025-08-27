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
        _SRC = "def main():\n    n, k = list(map(int, input().split()))\n    even = 0\n    odd = 0\n    for elem in input().split():\n        if int(elem) % 2 == 0:\n            even += 1\n        else:\n            odd += 1\n    turns = n - k\n    if turns == 0:\n        if odd % 2 == 1:\n            return \"Stannis\"\n        else:\n            return \"Daenerys\"\n    if turns % 2 == 0:\n        if k % 2 == 1 and even <= turns // 2:\n            return \"Stannis\"\n        else:\n            return \"Daenerys\"\n    else:\n        if k % 2 == 0 and even <= turns // 2 or odd <= turns // 2:\n            return \"Daenerys\"\n        else:\n            return \"Stannis\"\nprint(main())\n\n\n\n"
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
