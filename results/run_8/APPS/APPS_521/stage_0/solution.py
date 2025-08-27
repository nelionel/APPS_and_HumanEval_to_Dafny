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
        _SRC = "input()\ns = input()\n\nif 'MM' in s or 'YY' in s or 'CC' in s:\n    print ('No')\nelif s.startswith('?') or s.endswith('?'):\n    print ('Yes')\nelif '??' in s:\n    print ('Yes')\nelif 'C?C' in s or 'M?M' in s or 'Y?Y' in s:\n    print ('Yes')\nelse:\n    print ('No')"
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
