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
        _SRC = "q=int(input())\ns=input().split()\na=[int(s[1])]\nsum1=a[0]\npos=-1\nmean=sum1\nfin=''\nfor i in range(q-1):\n    n=len(a)\n    s=input().split()\n    if(s[0]=='1'):\n        a.append(int(s[1]))\n        sum1+=(a[-1]-a[-2])\n        mean=sum1/(pos+2)\n        n=len(a)\n    \n        #print(sum1,pos,i+1)\n        while(pos<n-2 and a[pos+1]<mean):\n            pos+=1\n            sum1+=a[pos]\n            \n            mean=sum1/(pos+2)\n        #print(sum1,pos,i+1)\n    else:\n        #print(sum1,pos)\n        fin+=str(a[-1]-mean) + '\\n'\nprint(fin)\n\n\n"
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
