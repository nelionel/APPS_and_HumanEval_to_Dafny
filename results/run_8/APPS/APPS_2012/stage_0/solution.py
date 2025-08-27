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
        _SRC = "import sys\n\nn = int(input())\nc = list(map(int, input().split()))\ncc = ord('a')\nans = \"\"\ncur = n - 1\nif 1:\n    cur = n - 1\n    while cur >= 0:\n        while c[cur] > 0:\n            if chr(cc) > 'z':\n                cc = ord('a')\n            ans += chr(cc) * (cur + 1)\n            c[cur] -= 1\n            for i in range(cur):\n                c[i] -= (cur - i + 1)\n            cc += 1\n        cur -= 1\n    print(ans)\n\n    \n"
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
