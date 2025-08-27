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
        _SRC = "from heapq import heappop, heappush\nn , q = map(int,input().split())\nenzi = [[0,0] for i in range(n)]\nyouti = [[] for i in range(2*10**5)]\nsaikyo = [0 for i in range(2*10**5)]\nans = []\n\nfor i in range(n):\n    a , b = map(int,input().split())\n    enzi[i] = [a,b-1]\n    heappush(youti[b-1],(-a,i))\n\nfor i in range(2*10**5):\n    if youti[i]:\n        now = heappop(youti[i])\n        saikyo[i] = -now[0]\n        heappush(ans,(-now[0],i))\n        heappush(youti[i],now)\n\nfor _ in range(q):\n    c , d = map(lambda x:int(x)-1,input().split())\n    heappush(youti[d],(-enzi[c][0],c))\n    moto = enzi[c][1]\n    enzi[c][1] = d\n    \n    while True:\n        if youti[moto]:\n            now = heappop(youti[moto])\n            if enzi[now[1]][1] == moto:\n                if saikyo[moto] != -now[0]:\n                    saikyo[moto] = -now[0]\n                    heappush(ans,(-now[0],moto))\n                heappush(youti[moto],now)\n                break\n        else:\n            saikyo[moto] = 0\n            break\n    while True:\n        now = heappop(youti[d])\n        if enzi[now[1]][1] == d:\n            if saikyo[d] != -now[0]:\n                saikyo[d] = -now[0]\n                heappush(ans,(-now[0],d))\n            heappush(youti[d],now)\n            break\n    \n    while True:\n        now = heappop(ans)\n        if saikyo[now[1]] == now[0]:\n            print(now[0])\n            heappush(ans,now)\n            break"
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
