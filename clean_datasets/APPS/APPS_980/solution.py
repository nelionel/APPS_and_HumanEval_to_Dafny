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
        _SRC = "read=lambda:list(map(int,input().split()))\nfrom collections import Counter as co\nk,n=read()\ns=input()\nrepeated=(len(s)!=len(set(s)))\netalon=co(s)\na=[]\nkk=[]\nap=a.append\n\nfor i in range(k-1):\n    ap(input())\n    if co(a[-1])!=etalon:\n        print(-1)\n        return\n\nss=False\nfor i in a:\n    if i!=s:\n        ss=i\n        for j in range(len(s)):\n            if s[j]!=ss[j]:\n                kk.append(j)\n        break\n\nif len(kk)>4:\n    print(-1)\n    return\n\nif ss:\n    if repeated:\n        for i in a:\n            k = 0\n            for j in range(len(i)):\n                if s[j] != i[j]: k += 1\n            if k != 0 and k != 2: break\n        else:\n            print(s)\n            return\n\n    if len(kk)!=2:\n        for i in range(len(kk)):\n            for j in range(i):\n                stry=s[:kk[j]]+s[kk[i]]+s[kk[j]+1:kk[i]]+s[kk[j]]+s[kk[i]+1:]\n                #print(stry)\n                for u in a:\n                    k = 0\n                    for j in range(len(u)):\n                        if stry[j] != u[j]: k += 1\n                    #print(stry,i,k)\n                    if not(k==0 and repeated) and k != 2: break\n                else:\n                    print(stry)\n                    return\n\n    if len(kk)==2:\n        for change in kk:\n            for i in range(len(s)):\n                if change==i:\n                    continue\n\n                if i >change:\n                    stry = s[:change] + s[i] + s[change + 1:i] + s[change] + s[i + 1:]\n                else:\n                    stry = s[:i] + s[change] + s[i + 1:change] + s[i] + s[change + 1:]\n\n                for u in a:\n                    k = 0\n                    for j in range(len(u)):\n                        if stry[j] != u[j]: k += 1\n                    #print(stry,i,k)\n                    if not(k==0 and repeated) and k != 2: break\n                else:\n                    print(stry)\n                    return\n    print(-1)\n\nelse:\n    if repeated:\n        print(s)\n        return\n    print(s[1]+s[0]+s[2:])\n"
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
