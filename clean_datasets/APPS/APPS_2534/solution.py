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
        _SRC = "try:\r\n    r, c = map(int, input().split())\r\n    mat = []\r\n    for i in range(r):\r\n        arr=list(map(int, input().split()))\r\n        mat.append(arr)\r\n    flag=0\r\n    arr1=[]\r\n    for x in range(c):\r\n        arr = []\r\n        for j in range(r):\r\n            arr.append(mat[j][x])\r\n        arr1.append(arr)\r\n    i=0\r\n    for i in range(r):\r\n        for j in range(c):\r\n            if mat[i][j]==max(arr1[j]) and mat[i][j]==min(mat[i]):\r\n                flag=1\r\n                print(mat[i][j])\r\n                break\r\n        if flag==1:\r\n            break\r\n    if flag==0:\r\n        print(\"GUESS\")\r\nexcept:\r\n    pass"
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
