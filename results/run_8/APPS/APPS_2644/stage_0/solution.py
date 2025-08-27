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
        _SRC = "import sys\n \ninput = sys.stdin.readline\nN = int(input())\nP = list(map(int, input().split()))\n \ntarget = 1\nans = []\ni = 0\nwhile i < N: \n    if P[i] == target:\n        for j in range(i, target-1, -1):\n            P[j], P[j-1] = P[j-1], P[j]\n            ans.append(j)\n    \n        target = i+1\n        # print(\"i\", i, \"target\", target)\n    i += 1\n \n# print(P)\nif len(ans) != N-1:\n    print(-1)\n    return\nfor i in range(N):\n    if P[i] != i+1:\n        print(-1)\n        return\n \nprint(*ans, sep=\"\\n\")"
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
