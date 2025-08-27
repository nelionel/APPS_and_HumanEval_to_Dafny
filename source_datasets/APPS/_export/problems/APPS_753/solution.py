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
        _SRC = "import fractions\n\ndef solve(a, b, c, d):\n    if a * d == b * c:\n        return \"0/1\"\n    elif a / c > b / d:\n        return str(fractions.Fraction(a * d - c * b, a * d))\n    else:\n        return str(fractions.Fraction(c * b - a * d, c * b))\n\ndef test():\n    assert solve(1, 1, 3, 2) == \"1/3\"\n    assert solve(4, 3, 2, 2) == \"1/4\"\n    assert solve(1, 1, 1, 1) == \"0/1\"\n    print(\"test passes\")\n\n##test()\na, b, c, d = tuple(map(int, input().split()))\nprint(solve(a, b, c, d))\n    \n"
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
