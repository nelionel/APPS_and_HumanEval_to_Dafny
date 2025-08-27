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
        _SRC = "n = int(input())\na = list(map(int,input().split()))\nb = list(map(int,input().split()))\ncnt = 0\nfor i in range(n):\n    if a[i] != b[i]:\n        cnt += 1 \n        \nif cnt == 1:\n    done = list(range(1,n+1))\n    x = 0\n    for i in range(n):\n        if a[i] == b[i]:\n            try:\n                done.remove(a[i])\n            except:\n                pass\n        else:\n            x = i\n            try:\n                done.remove(a[i])\n            except:\n                pass\n            try:\n                done.remove(b[i])\n            except:\n                pass\n    arr = a[::]\n    arr[x] = done[0]\n    for i in arr:\n        print(i,end = ' ')\n        \nelse:\n    arr = a[::]\n    x = -1\n    y = -1\n    for i in range(n):\n        if a[i] == b[i]:\n            pass\n        else:\n            if x == -1:\n                x = i\n            else:\n                y = i\n    br = arr[::]\n    arr[x] = b[x]\n    br[y] = b[y]\n    if len(set(br)) == n:\n        arr = br[::]\n    for i in arr:\n        print(i,end = ' ')           \n        "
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
