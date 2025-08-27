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
        _SRC = "###Prediction and Restriction\nn,k=list(map(int,input().split()))\nr,s,p=list(map(int,input().split()))\nt=input()\nwin=[False]*n\ndef janken(char):\n    if char=='r':\n        return p\n    elif char=='s':\n        return r\n    else:\n        return s\ncnt=0\nfor i in range(n):\n    if i-k<0:\n        point=janken(t[i])\n        cnt+=point\n        win[i]=True\n    else:\n        if t[i]!=t[i-k]:\n            point=janken(t[i])\n            cnt+=point\n            win[i]=True\n        else:\n            if not win[i-k]:\n                point=janken(t[i])\n                cnt+=point\n                win[i]=True\n\nprint(cnt)\n"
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
