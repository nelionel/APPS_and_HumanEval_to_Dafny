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
        _SRC = "import sys\ninput = sys.stdin.readline\nn=int(input())\na=list(map(int,input().split()))\nplanks=[0]*100000\npairs=0\nsquares=0\nfor x in a:\n    planks[x-1]+=1\n    if planks[x-1]%2==0:\n        pairs+=1\n        if planks[x-1]%4==0:\n            squares+=1\nfor f in range(int(input())):\n    inp=list(input().split())\n    p=inp[0]\n    i=int(inp[1])\n    i-=1\n    if p==\"+\":\n        planks[i]+=1\n        if planks[i]%2==0:\n            pairs+=1\n            if planks[i]%4==0:\n                squares+=1\n    else:\n        if planks[i]%2==0:\n            pairs-=1\n            if planks[i]%4==0:\n                squares-=1\n        planks[i]-=1\n    if squares>0 and pairs>3:\n        print(\"YES\")\n    else:\n        print(\"NO\")"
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
