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
        _SRC = "from functools import reduce\ndef main():\n    from sys import stdin\n    from operator import xor\n    from functools import reduce\n    x, res = reduce(xor, (input()[i] == '1' for i in range(0, int(input()) * 2, 2))), []\n    input()\n    for s in stdin.read().splitlines():\n        if s == '3':\n            res.append(\"01\"[x])\n        else:\n            x ^= True\n    print(''.join(res))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
