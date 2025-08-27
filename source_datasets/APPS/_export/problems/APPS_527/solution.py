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
        _SRC = "# coding: utf-8\n# hello world\u3068\u8868\u793a\u3059\u308b\n#float\u578b\u3092\u8a31\u3059\u306a\n#numpy\u306fpython\u3067\nimport sys\ninput = sys.stdin.readline\nsys.setrecursionlimit(10**7)\nfrom collections import Counter, deque\nfrom collections import defaultdict\nfrom itertools import combinations, permutations, accumulate, groupby, product\nfrom bisect import bisect_left,bisect_right\nfrom heapq import heapify, heappop, heappush\nfrom math import floor, ceil,pi,factorial\nfrom operator import itemgetter\ndef I(): return int(input())\ndef MI(): return list(map(int, input().split()))\ndef LI(): return list(map(int, input().split()))\ndef LI2(): return [int(input()) for i in range(n)]\n#def MXI(): return [LI() for i in range(n)]\u3000\ndef SI(): return input().rstrip()\ndef printns(x): print(('\\n'.join(x)))\ndef printni(x): print(('\\n'.join(list(map(str,x)))))\ninf = 10**17\nmod = 10**9 + 7\ns=SI()\nt=SI()\na=len(s)\nb=len(t)\n#\u30a2\u30eb\u30d5\u30a1\u30d9\u30c3\u30c8\u304b\u3089\u6570\u5b57\u3078\u3068\u5909\u63db\u3059\u308b\u8f9e\u66f8\nalphasm=[chr(i) for i in range(97, 97+26)]\nalphadic={}\nfor i in range(26):\n    alphadic[alphasm[i]]=i\nstrlis=[[] for i in range(26)]\n#print(alphadic)\n#print(strlis)\nfor i in range(a):\n    strlis[alphadic[s[i]]].append(i)\n#print(strlis)\nrd=0\npos=-1\n#print(strlis[a])\ni=0\nwhile i<b:\n    if len(strlis[alphadic[t[i]]])==0:\n        print((-1))\n        return\n        #print(\"a\")\n    if pos==-1:\n        pos=strlis[alphadic[t[i]]][0]\n        i+=1\n        #print(\"b\")\n    elif strlis[alphadic[t[i]]][-1]<=pos:\n        rd+=1\n        pos=-1\n        #print(\"c\")\n    else:\n        pos=strlis[alphadic[t[i]]][bisect_right(strlis[alphadic[t[i]]],pos)]\n        i+=1\n        #print(\"d\")\n    #print(rd,pos)\nprint((rd*a+pos+1))\n\n\n    \n        \n#\u73fe\u5728\u306e\u5468\u56de\u6570\u3001\u4f55\u500b\u76ee\u304b\u306e\u60c5\u5831\u3092\u6301\u3063\u3066\u304a\u304f\n#\u6b21\u306e\u5468\u56de\u306b\u884c\u304f\u304b\u3069\u3046\u304b\u306e\u5224\u5b9a \u884c\u304b\u306a\u3044\u306a\u3089\u4e8c\u5206\u63a2\u7d22\n\n\n\n\n            \n    \n"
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
