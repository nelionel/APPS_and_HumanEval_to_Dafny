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
        _SRC = "# import numpy as np\nfrom collections import deque\n\ndef solve(): #H, W, CH, CW, DH, DW, S):\n\tH,W=list(map(int,input().split()))\n\tCH,CW=list(map(int,input().split()))\n\tDH,DW=list(map(int,input().split()))\n\tS=[input() for _ in range(H)]\n\n\t# \u5f8c\u306e\u6761\u4ef6\u5206\u5c90\u3092\u7c21\u7565\u5316\u3059\u308b\u305f\u3081\u30ef\u30fc\u30d7\u3057\u3066\u3082\u8ff7\u8def\u5916\u306b\u51fa\u306a\u3044\u3088\u3046\u306b\u58c1\u3067\u56f2\u3080\n\tS = ['##{}##'.format(row) for row in S]\n\tS.insert(0, '##{}##'.format('#' * W))\n\tS.insert(0, '##{}##'.format('#' * W))\n\tS.append('##{}##'.format('#' * W))\n\tS.append('##{}##'.format('#' * W))\n\n\n\tMAX_COST = 10 ** 9\n\tCost=[ [ MAX_COST for _ in range(W+4)] for _ in range(H+4)]\n\t# Cost = np.full((H,W),MAX_COST)\n\n\t# print(S)\n\n\tans = -1\n\n\tcost0 = deque()\n\n\tcost0.append((CH+1,CW+1,0))\n\tCost[CH+1][CW+1] = 0;\n\n\t# used = set()\n\twalk=[(1,0),(0,1),(-1,0),(0,-1)]\n\twarp = [ (i,j) for i in range(-2,3) for j in range(-2,3) if (i, j) not in [(0, 0)] + walk ]\n\t# print(warp)\n\n\tcost1 = deque()\n\n\twhile cost0:\n\t\th,w,c=cost0.popleft()\n\t\tcost1.append((h,w,c))\n\n\t\tfor i,j in walk:\n\t\t\tdh = h+i\n\t\t\tdw = w+j\n\t\t\tif S[dh][dw] == '.' and c < Cost[dh][dw]:\n\t\t\t\tCost[dh][dw] = c\n\t\t\t\t# print(\"updl \", i,j,dh,dw,c)\n\t\t\t\tcost0.appendleft((dh,dw,Cost[dh][dw]))\n\n\t\tif len(cost0) == 0:\n\n\t\t\twhile cost1:\n\t\t\t\th,w,c=cost1.popleft()\n\t\t\t\t# print(h,w,c)\n\t\t\t\tfor i,j in warp:\n\t\t\t\t\tdh = h+i\n\t\t\t\t\tdw = w+j\n\t\t\t\t\t# print(i,j)\n\t\t\t\t\tif S[dh][dw] == '.' and c + 1 < Cost[dh][dw]:\n\t\t\t\t\t\tCost[dh][dw] = c + 1\n\t\t\t\t\t\tcost0.append((dh,dw,Cost[dh][dw]))\n\n\n\tif Cost[DH+1][DW+1] == MAX_COST:\n\t\tprint((-1))\n\telse:\n\t\tprint((Cost[DH+1][DW+1]))\n\n\ndef __starting_point():\n\n\t# S=[input() for _ in range(H)]\n\n\tsolve() #H, W, CH, CW, DH, DW, S)\n\n__starting_point()"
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
