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
        _SRC = "# cook your dish here\nn, m, k =map(int, input().split())\nblasters=[]\nfor _ in range(k):\n    blasters.append(list(map(int, input().split())))\ngrid=[[0 for _ in range(m)] for _ in range(n)]\nfor blaster in blasters:\n    flag=0\n    x, y, t, f = blaster\n    x-=1 \n    y-=1\n    grid[x][y]=-1\n    for i in range(n):\n        if i+y-t-abs(x-i)>=0 and (i+y-t-abs(x-i))%f==0:\n            if i>x:\n                flag=1\n            grid[i][y]=-1\n        if i>x and flag==0:\n            break\n    flag=0\n    for j in range(m):\n        if j+x-t-abs(y-j)>=0 and (j+x-t-abs(y-j))%f==0:\n            if j>y:\n                flag=1\n            grid[x][j]=-1\n        if j>y and flag==0:\n            break\nfor i in range(1,n):\n    if grid[i-1][0]==-1:\n        grid[i][0]=-1\nfor j in range(1,m):\n    if grid[0][j-1]==-1:\n        grid[0][j]=grid[0][j-1]\nfor i in range(1,n):\n    for j in range(1,m):\n        if grid[i][j-1]==-1 and grid[i-1][j]==-1:\n            grid[i][j]=-1\nif grid[-1][-1]==0:\n    print('YES')\n    print(n+m-2)\nelse:\n    print('NO')"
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
