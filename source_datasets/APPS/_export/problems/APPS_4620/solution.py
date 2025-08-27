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
        _SRC = "def LIHW(h):\n    return [list(map(int, input().split())) for _ in range(h)]\n\n\nN = int(input())\nX = LIHW(N-1)\n\nfor i in range(N-1):\n    time = [0]*N\n    time[i] = X[i][1]+X[i][0]\n    for j in range(i+1, N-1):\n        if time[j-1] <= X[j][1]:\n            time[j] = X[j][1]+X[j][0]\n        else:\n            if (time[j-1]-X[j][1]) % X[j][2] == 0:\n                time[j] = time[j-1] + X[j][0]\n            else:\n                time[j] = time[j-1] + X[j][0]+X[j][2] - \\\n                    ((time[j-1]-X[j][1]) % X[j][2])\n    print(time[j])\nprint(0)"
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
