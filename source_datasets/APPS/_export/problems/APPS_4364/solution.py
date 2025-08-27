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
        _SRC = "s=input()\ns1=int(s[0]+s[1])\ns2=int(s[2]+s[3])\nif (0<s1<13)and(0<s2<13):\n    print(\"AMBIGUOUS\")\nelif (0<s1<13):\n    print(\"MMYY\")\nelif (0<s2<13):\n    print(\"YYMM\")\nelse:\n    print(\"NA\")"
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
