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
        _SRC = "def main():\n    a, b = map(int, input().split(\":\"))\n    c = int(input())\n\n    a += c // 60\n    b += c % 60\n    if b > 59:\n        b %= 60\n        a += 1\n\n    aa = str(a % 24)\n    if len(aa) < 2:\n        aa = \"0\" + aa\n\n    bb = str(b % 60)\n    if len(bb) < 2:\n        bb = \"0\" + bb\n\n    print(aa + \":\" + bb)\n\ndef __starting_point():\n    main()\n__starting_point()"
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
