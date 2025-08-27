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
        _SRC = "def main():\n    n,m = list(map(int, input().split()))\n    r,c = list(map(int, input().split()))\n    L,R = list(map(int, input().split()))\n    lab = [input() for _ in range(n)]\n    \n    r -= 1\n    c -= 1\n \n    inf = n*m+1\n    dist = [[inf] * m for _ in range(n)]\n    dist[r][c] = 0\n    \n    Q = [(r,c)]\n    for x,y in Q:\n        d = dist[x][y]\n        if x < n - 1 and dist[x + 1][y] > d and lab[x + 1][y] == '.':\n            dist[x + 1][y] = d\n            Q.append((x + 1, y))\n \n        if 0 < x and dist[x - 1][y] > d and lab[x - 1][y] == '.':\n            dist[x - 1][y] = d\n            Q.append((x - 1, y))\n        \n        if 0 < y and dist[x][y - 1] > d and lab[x][y - 1] == '.':\n            dist[x][y - 1] = d + 1\n            Q.append((x, y - 1))\n        \n        if y < m - 1 and dist[x][y + 1] > d and lab[x][y + 1] == '.':\n            dist[x][y + 1] = d + 1\n            Q.append((x, y + 1))\n    ans=0\n    for i in range(n):\n        for j in range(m):\n            d = dist[i][j]\n            if d < inf:\n                right = (d + (j - c))//2\n                left =  (d - (j - c))//2\n                if right <= R and left <= L:\n                    ans+=1\n    print(ans)\nmain()\n#Code By:pajenegod\n"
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
