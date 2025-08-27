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
        _SRC = "def main():\n    lst = list(tuple(map(int, input().split())) for _ in range(int(input())))\n    res = []\n    try:\n        for a, b in reversed(lst):\n            w, tmp = 1, ['(']\n            while w < a:\n                x = res.pop()\n                w += len(x)\n                tmp.append(x)\n            if w > b:\n                raise IndexError\n            else:\n                tmp.append(')')\n                res.append(''.join(tmp))\n    except IndexError:\n        print('IMPOSSIBLE')\n        return\n    print(''.join(reversed(res)))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
