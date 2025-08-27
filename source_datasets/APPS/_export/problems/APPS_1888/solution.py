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
        _SRC = "data = input().split(\" \")\nn = int(data[0])\nm = int(data[1])\ndebts = []\ntotal = 0\nfor i in range(n):\n\tdebts.append(0)\nfor i in range(m):\n\tdata = input().split(\" \")\n\tdata = [int(x) for x in data]\n\tdebts[data[0]-1] -= data[2]\n\tdebts[data[1]-1] += data[2]\n\nfor i in range(len(debts)):\n\tif debts[i] < 0:\n\t\ttotal += (debts[i]*-1)\n\nprint(total)"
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
