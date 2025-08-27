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
        _SRC = "x = int(input())\ny = list(map(int, input().split(' ')))\nbad = x//2\ns = 0\nt=0\ny = y + y\nfor i in range(bad):\n    s += y[2*i]\n    # print(\"adding {} to s\".format(2*i))\n    t += y[2*i+1]\n    # print(\"adding {} to t\".format(2*i+1))\n\nmini = min(s, t)\nfor i in range(bad):\n    s -= y[2*i]\n    # print(\"subing {} to s\".format(2*i))\n\n    s += y[2*(bad+i)]\n    # print(\"adding {} to s\".format(2*(bad+i)))\n\n    t -= y[2*i+1]\n    # print(\"sub {} to t\".format(2*i+1))\n\n    t += y[2*(bad+i)+1]\n    # print(\"adding {} to t\".format(2*(bad+i)+1))\n\n    mini = min(mini, min(s, t))\nprint(sum(y)//2-mini)"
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
