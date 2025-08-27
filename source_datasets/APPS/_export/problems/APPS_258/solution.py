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
        _SRC = "n=int(input())\ns=input()\nleft=0\nright=0\nleft_ques=0\nright_ques=0\nfor i in range(n):\n    if i<n//2:\n        if s[i]=='?':\n            left_ques+=1\n        else :\n            left+=int(s[i])\n    else :\n        if s[i]=='?':\n            right_ques+=1\n        else :\n            right+=int(s[i])\nx=min(left_ques,right_ques)\nleft_ques-=x\nright_ques-=x\nif left_ques==0 and right_ques==0:\n    if left==right:\n        print(\"Bicarp\")\n    else :\n        print(\"Monocarp\")\nelse :\n    if left_ques==0:\n        if right_ques%2==0:\n            x=9*(right_ques//2)+right\n            if x==left:\n                print(\"Bicarp\")\n            else :\n                print(\"Monocarp\")\n        else :\n            print(\"Monocarp\")\n    else :\n        if left_ques%2==0:\n            x=9*(left_ques//2)+left\n            if x==right:\n                print(\"Bicarp\")\n            else :\n                print(\"Monocarp\")\n        else :\n            print(\"Monocarp\")"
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
