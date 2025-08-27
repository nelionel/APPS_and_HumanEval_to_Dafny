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
        _SRC = "N = int(input())\ntable = []\nfor i in range(N):\n    table.append(list(map(int, input().split())))\n\nfor i in range(N):\n    for j in range(N):\n        if table[i][j] == 1:\n            continue\n        flg = False\n        for s in range(N):\n            for t in range(N):\n                if table[i][j] == table[i][s] + table[t][j]:\n                    flg = True\n                    break\n        if not flg:\n            print(\"No\")\n            return\nprint(\"Yes\")\n"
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
