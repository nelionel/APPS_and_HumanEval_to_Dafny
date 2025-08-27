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
        _SRC = "import operator\n\n\nn = int(input())\nxs = list(map(int, str.split(input())))\nif xs == sorted(xs):\n\n    print(0)\n\nelse:\n\n    swaps = []\n    counter = 0\n    while xs:\n\n        i = xs.index(min(xs))\n        if i:\n\n            swaps.append(str.format(\"{} {}\", counter, i + counter))\n\n        xs[0], xs[i] = xs[i], xs[0]\n        xs.pop(0)\n        counter += 1\n\n    print(len(swaps))\n    print(str.join(\"\\n\", swaps))\n"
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
