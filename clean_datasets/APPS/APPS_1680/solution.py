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
        _SRC = "def binary(n):\n    curr=0\n    while(n>0):\n        if(n%2):\n            curr+=1\n        n=n//2\n    return curr\nl=input().split()\nn=int(l[0])\nk=int(l[1])\nl=input().split()\nli=[int(i) for i in l]\narr=[]\nfor i in range(2**15):\n    if(binary(i)==k):\n        arr.append(i)\nhashi=dict()\nfor i in li:\n    if i in hashi:\n        hashi[i]+=1\n    else:\n        hashi[i]=1\ncount=0\nfor i in hashi:\n    for j in arr:\n        if((i^j) in hashi):\n            if((i^j)==i):\n                count=count+(hashi[i]*(hashi[i]-1))\n            else:\n                count=count+(hashi[i]*hashi[i^j])\nprint(count//2)"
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
