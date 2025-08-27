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
        _SRC = "inpt=input().split(' ')\nn=int(inpt[0])\nk=int(inpt[1])\ni_lst=[]\nj_lst=[]\nm=0\ninpt=input().split(' ')\nfor i in range(len(inpt)):\n    inpt[i]=int(inpt[i])\nfor i in range(k):\n    mn=min(inpt)\n    mx=max(inpt)\n    if mn!=mx:\n        i_mn=inpt.index(mn)\n        i_mx=inpt.index(mx)\n        inpt[i_mn]+=1\n        inpt[i_mx]-=1\n        i_lst.append(i_mx)\n        j_lst.append(i_mn)\n        m+=1\n    else:\n        break\n#print(inpt)\ninstblity=max(inpt)-min(inpt)\nprint(str(instblity)+' '+str(m))\nfor i in range(len(i_lst)):\n    print(str(i_lst[i]+1)+' '+str(j_lst[i]+1))\n"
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
