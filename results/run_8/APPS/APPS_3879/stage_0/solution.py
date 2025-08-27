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
        _SRC = "def solve(N, As):\n    core = find_core(As[0])\n    for a in As[1:]:\n        core_a = find_core(a)\n        if core != core_a:\n            return False\n    return True\n\ndef find_core(a):\n    while a % 2 == 0:\n        a //= 2\n    while a % 3 == 0:\n        a //= 3\n    return a\n\nN = int(input())\nAs = list(map(int, input().split()))\nif solve(N, As):\n    print('Yes')\nelse:\n    print('No')\n"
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
