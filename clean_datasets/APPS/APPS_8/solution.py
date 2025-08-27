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
        _SRC = "cards=list(input().split())\nlm=[0]*9\nlp=[0]*9\nls=[0]*9\nfor item in cards:\n    if item[1]=='m':\n        lm[int(item[0])-1]+=1\n    elif item[1]=='p':\n        lp[int(item[0])-1]+=1\n    else :\n        ls[int(item[0])-1]+=1\nif max(lm)==3 or max(lp)==3 or max(ls)==3:\n    print(0)\nelse :\n    flag=0\n    def seq_checker(li):\n        flag=0\n        for i in range(9):\n            if flag==0:\n                if lm[i]==1:\n                    flag=1\n            else :\n                if lm[i]==1:\n                    flag+=1\n                else :\n                    break\n        return flag\n    if seq_checker(lm)==3 or seq_checker(lp)==3 or seq_checker(ls)==3:\n        print(0)\n    elif max(lm)==2 or max(lp)==2 or max(ls)==2:\n        print(1)\n    else :\n        m=0\n        for i in range(0,7):\n            m=max(sum(lm[i:i+3]),sum(lp[i:i+3]),sum(ls[i:i+3]),m)\n        print(3-m)"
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
