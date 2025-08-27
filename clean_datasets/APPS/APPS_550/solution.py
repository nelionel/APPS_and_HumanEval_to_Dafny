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
        _SRC = "import sys\n\n\ndef normalize(s):\n    s = s.lower()\n    s = s.replace(\"o\", \"0\")\n    s = s.replace(\"l\", \"1\")\n    s = s.replace(\"i\", \"1\")\n    return s\n\n\nquery = normalize(next(sys.stdin).strip())\nn = int(next(sys.stdin).strip())\n\nfor line in sys.stdin:\n    line = normalize(line.strip())\n    if query == line:\n        print(\"No\")\n        return\n\nprint(\"Yes\")\n"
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
