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
        _SRC = "S = input()\nT = input()\n\ns = [[] for i in range(26)]\nt = [[] for i in range(26)]\n\nfor i in range(len(S)):\n    s[ord(S[i])-97].append(i)\n    t[ord(T[i])-97].append(i)\n\ns = sorted(s)\nt = sorted(t)\nif s == t:\n    print(\"Yes\")\nelse:\n    print(\"No\")"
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
