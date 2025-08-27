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
        _SRC = "def main():\n    v = {\n        \"1\" : 2,\n        \"2\" : 5,\n        \"3\" : 5,\n        \"4\" : 4,\n        \"5\" : 5,\n        \"6\" : 6,\n        \"7\" : 3,\n        \"8\" : 7,\n        \"9\" : 6,\n        \"0\" : 6\n    }\n    a, b = map(int, input().split())\n    answer = 0\n\n    for i in range(a, b + 1):\n        s = str(i)\n\n        for e in s:\n            answer += v[e]\n\n    print(answer)\n\n\n\ndef __starting_point():\n    main()\n__starting_point()"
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
