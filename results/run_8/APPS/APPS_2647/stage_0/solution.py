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
        _SRC = "import copy\nh,w =list(map(int,input().split()))\n\ns = [[]*w for _ in range(h)]\nwhite =0\nfor i in range(h):\n    t = input()\n    for j in range(w):\n        if t[j] == \".\":\n            white += 1\n            s[i].append(10**5)\n        elif t[j] == \"#\":\n            s[i].append(t[j])\nnow = [0,0]\nsteps =[]\nsteps.append(now)\ndirection = []\ns[0][0] =0\na = [2]\nwhile len(steps) >0:\n    now = copy.copy(steps[0])\n    if s[now[0]][now[1]] ==\"#\":\n        continue\n    for k in [[0,1],[1,0],[-1,0],[0,-1]]:\n        now = copy.copy(steps[0])\n        if now[0] + k[0] >=0 and now[0] + k[0] < h:\n            now[0] += k[0]\n            if now[1] + k[1] >=0 and now[1] + k[1] <w:\n                now[1] += k[1]\n                if s[now[0]][now[1]] == 10**5:\n                    if not [now[0],now[1]] in steps:\n                        steps.append([now[0],now[1]])\n            else:\n                continue\n        else:\n            continue\n    # if s[steps[0][0]][steps[0][1]] ==0:\n    #     steps.pop(0)\n    #     continue\n    if s[steps[0][0]][steps[0][1]] >10**4:\n        direction =[]\n        for l in [[0,1],[1,0],[-1,0],[0,-1]]:\n            if steps[0][0]+l[0]>=0 and steps[0][0]+l[0]<h and steps[0][1]+l[1]< w and steps[0][1]+l[1] >=0 and s[steps[0][0]+l[0]][steps[0][1]+l[1]] != \"#\":\n                s[steps[0][0]][steps[0][1]]=min(s[steps[0][0]+l[0]][steps[0][1]+l[1]]+1,s[steps[0][0]][steps[0][1]])\n    steps.pop(0)\nif s[h-1][w-1] == \"#\" or s[h-1][w-1] == 10**5:\n    print((-1))\nelse:\n    print((white-1 - s[h-1][w-1]))\n\n\n\n\n\n\n\n"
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
