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
        _SRC = "# python3\n\n\ndef readline(): return tuple(map(int, input().split()))\n\n\ndef readlines(count): return (readline() for __ in range(count))\n\n\ndef main():\n    n, = readline()\n    degree = [0] * n\n    root = None\n    for (a, b) in readlines(n - 1):\n        degree[a - 1] += 1\n        degree[b - 1] += 1\n\n    for (x, d) in enumerate(degree, start=1):\n        if d > 2:\n            if root is None:\n                root = x\n            else:\n                print(\"No\")\n                return\n\n    if root is None:\n        root = 1\n\n    ways = [i for (i, d) in enumerate(degree, start=1) if d == 1 and i != root]\n    print(\"Yes\")\n    print(len(ways))\n    print(\"\\n\".join(map(f\"{root} {{}}\".format, ways)))\n\n\nmain()\n"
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
