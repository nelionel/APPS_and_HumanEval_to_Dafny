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
        _SRC = "s, t = input(), input()\nsx, tx = str(sorted(s)), str(sorted(t))\n\ndef subset(s, t):\n    i = 0\n    for c in s:\n        if c == t[i]: i += 1\n        if i == len(t): break\n    return i == len(t)\n\nif sx == tx:\n    print(\"array\")\nelif subset(s, t):\n    print(\"automaton\")\nelif subset(sx, tx):\n    print(\"both\")\nelse:\n    print(\"need tree\")\n"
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
