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
        _SRC = "import sys\nimport string\n\n\ndef ria():\n    return [int(i) for i in input().split()]\n\n\nn = ria()[0]\nar = ria()\n\nif n == 1:\n    print(ar[0])\n    return\n\nonlyNegs = True\nonlyPos = True\n\nif max(ar) >= 0:\n    onlyNegs = False\nif min(ar) <= 0:\n    onlyPos = False\n\nif onlyNegs:\n    print(abs(sum(ar)) + max(ar) * 2)\n    return\n\nif onlyPos:\n    print(abs(sum(ar)) - min(ar) * 2)\n    return\n\nprint(sum([abs(i) for i in ar]))\n"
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
