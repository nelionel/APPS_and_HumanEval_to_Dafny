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
        _SRC = "import sys\ninput = sys.stdin.readline\n\ntestcases=int(input())\n\nfor testcase in range(testcases):\n    n,m=list(map(int,input().split()))\n    MAP=[input().strip() for i in range(n)]\n    #print(MAP)\n\n    STR=[[] for i in range(26)]\n\n    for i in range(n):\n        for j in range(m):\n            if MAP[i][j]!=\".\":\n                STR[ord(MAP[i][j])-97].append([i,j])\n\n    #print(STR)\n\n    for s in range(25,-1,-1):\n        if STR[s]==[]:\n            continue\n        \n        x,y=STR[s][0]\n        z,w=STR[s][-1]\n        flag=1\n        \n        if x==z:\n            for k in range(y,w+1):\n                if MAP[x][k]>=chr(s+97):\n                    continue\n                else:\n                    flag=0\n                    break\n                \n            for u,v in STR[s]:\n                if u==x:\n                    continue\n                else:\n                    flag=0\n                    break\n\n        elif y==w:\n            for k in range(x,z+1):\n                if MAP[k][y]>=chr(s+97):\n                    continue\n                else:\n                    flag=0\n                    break\n                \n            for u,v in STR[s]:\n                if v==y:\n                    continue\n                else:\n                    flag=0\n                    break\n\n        else:\n            flag=0\n\n        if flag==0:\n            print(\"NO\")\n            break\n    else:\n        print(\"YES\")\n\n        for s in range(25,-1,-1):\n            if STR[s]!=[]:\n                ANS=s+1\n                ANONE=STR[s][0]\n                print(ANS)\n                break\n        else:\n            print(0)\n            continue\n\n        for ans in range(ANS):\n            if STR[ans]!=[]:\n                print(STR[ans][0][0]+1,STR[ans][0][1]+1,STR[ans][-1][0]+1,STR[ans][-1][1]+1)\n            else:\n                print(ANONE[0]+1,ANONE[1]+1,ANONE[0]+1,ANONE[1]+1)\n\n        \n\n            \n                \n            \n            \n\n        \n            \n"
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
