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
        _SRC = "import heapq\n\nn,k=list(map(int,input().split()))\nS=[list(map(int,input().split())) for i in range(n)]\n\nS.sort(key=lambda x:x[1],reverse=True)\n\nANS=0\nLENGTH=0\nH=[]\n\nfor x,y in S:\n    heapq.heappush(H,x)\n    LENGTH+=x\n    if len(H)>k:\n        z=heapq.heappop(H)\n        LENGTH-=z\n        \n    if ANS<LENGTH*y:\n        ANS=LENGTH*y\n\nprint(ANS)\n"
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
