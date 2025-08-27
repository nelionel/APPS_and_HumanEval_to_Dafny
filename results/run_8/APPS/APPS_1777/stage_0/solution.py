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
        _SRC = "n = int(input())\n\nls = [input() for _ in range(n)]\n\nbalance = [[0, 0] for _ in range(n)]\n\nfor i in range(n):\n\tfor j in range(len(ls[i])):\n\t\tbalance[i][0] = balance[i][0] + (1 if ls[i][j] == '(' else -1)\n\t\tbalance[i][1] = min(balance[i][1], balance[i][0])\n\nbalance2 = []\n\nfor i in range(n):\n\tif balance[i][0] < 0:\n\t\tif balance[i][1] >= balance[i][0]:\n\t\t\tbalance2.append(balance[i][0])\n\tif balance[i][0] >= 0:\n\t\tif balance[i][1] >= 0:\n\t\t\tbalance2.append(balance[i][0])\n\nbalance2.sort()\n\n\nanswer = 0\n\ni, j = 0, len(balance2) - 1\n\nwhile i < j:\n\tif balance2[i] + balance2[j] == 0:\n\t\tanswer += 1\n\t\ti += 1\n\t\tj -= 1\n\telif balance2[i] + balance2[j] < 0:\n\t\ti += 1\n\telif balance2[i] + balance2[j] > 0:\n\t\tj -= 1 \n\nprint(answer)\n\n\n\n"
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
