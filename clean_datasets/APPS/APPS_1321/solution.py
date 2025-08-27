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
        _SRC = "n = int(input())\nwihi = [list(map(int,input().split())) for i in range(n)]\nW = 0\nH = 1\nH1 = 1\nnum = 0\nfor i in wihi:\n    W += i[0]\n    H = max(H,i[1])\nfor i in range(n):\n    if num == 0:\n        if wihi[i][1] == H:\n            num = 1\n        else:\n            H1 = max(H1,wihi[i][1])\n    else:\n        H1 = max(H1,wihi[i][1])\nif H1 == H:\n    for i in wihi:\n        print((W - i[0]) * (H),end=\" \")\nelse:\n    for i in wihi:\n        if i[1] == H:\n            print((W - i[0]) * (H1),end=\" \")\n        else:\n            print((W - i[0]) * (H),end=\" \")\n    \n"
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
