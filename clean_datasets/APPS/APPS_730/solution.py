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
        _SRC = "a = [\n\"+------------------------+\",\n\"|#.#.#.#.#.#.#.#.#.#.#.|D|)\",\n\"|#.#.#.#.#.#.#.#.#.#.#.|.|\",\n\"|#.......................|\",\n\"|#.#.#.#.#.#.#.#.#.#.#.|.|)\",\n\"+------------------------+\"\n]\nn = int(input())\nrow = 1\npos = 1\n\nfor i in range(n):\n    a[pos] = a[pos][:row] + 'O' + a[pos][row + 1:]\n    pos += 1\n    if row != 1 and pos == 3:\n        pos += 1\n    if pos > 4:\n        pos = 1\n        row += 2\n\nfor x in a:\n    print(x)\n"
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
