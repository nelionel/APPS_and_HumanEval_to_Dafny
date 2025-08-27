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
        _SRC = "import copy\n\nn, k, x = map(int, input().split())\nc = list(map(int, input().split()))\nfor i in range(n):\n    c[i] = (c[i],0)\nans = 0\nfor i in range(n + 1):\n    c2 = copy.deepcopy(c)\n    c2.insert(i, (x,1))\n    while True:\n        dq = False\n        for i in range(len(c2) - 2):\n            if c2[i][0] == c2[i + 1][0] == c2[i + 2][0]:\n                le = i\n                re = i\n                while re < len(c2) and c2[re][0] == c2[le][0]:\n                    re += 1\n                c2 = c2[:le] + c2[re:]\n                dq = True\n                break\n        if not dq:\n            break\n    cntdel = 0\n    for a,b in c2:\n        if b==0:\n            cntdel+=1\n    ans = max(ans, n - cntdel)\nprint(ans)"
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
