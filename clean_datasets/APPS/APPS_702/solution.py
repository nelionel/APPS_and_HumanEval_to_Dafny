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
        _SRC = "n = int(input())\n\nboard =[]\n\nfor i in range(n):\n    board.append(list(input()))\n    \nf = 1\nfor i in range(n):\n    for j in range(n):\n        if board[i][j] == '.':\n            if i < n - 2 and j < n - 1 and j > 0 and board[i+1][j] == '.' and board[i+2][j] == '.' and board[i+1][j-1] == '.' and board[i+1][j+1] == '.':\n                board[i+1][j] = '#'\n                board[i+2][j] = '#'\n                board[i+1][j-1] = '#'\n                board[i+1][j+1] = '#'\n            else:\n                f = 0\n                break\n\nif f == 1:\n    print(\"YES\")\nelse:\n    print(\"NO\") "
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
