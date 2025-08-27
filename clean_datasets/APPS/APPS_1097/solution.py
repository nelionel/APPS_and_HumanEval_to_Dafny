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
        _SRC = "n, t, k = list(map(int, input().split()))\na   =   list(map(int, input().split()))\np   =   {}\ncnt =   0\n\ncur   = 1\nfloor = [[1]]\n\nfor ak in a:\n    arr  = [cur+i for i in range(1, ak+1)]\n    floor.append(arr)\n    cur += ak\n    \nfor i in range(1, t+1):\n    cnt += len(floor[i]) - 1\n    \n    if i == t:\n        cnt += 1\n        \n    for u in floor[i]:\n        p[u] = floor[i-1][0]\n        \nfor i in range(2, t+1):\n    if cnt <= k :\n        break\n        \n    j      =  1\n    min_   =  min(len(floor[i]), len(floor[i-1]))\n    \n    while j < min_ and cnt > k:\n        p[floor[i][j]] = floor[i-1][j]\n        cnt-=1\n        j+=1\n    \nif cnt == k:\n    print(n)\n    print('\\n'.join([str(u) + ' ' + str(v) for u, v in list(p.items())]))\nelse:\n    print(-1)\n# 7 3 3\n# 2 3 1\n\n#14 5 6\n#4 4 2 2 1\n\n# 10 3 9 \n# 3 3 3\n"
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
