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
        _SRC = "s = input()\nL = input()\nk = int(input())\n\n'''from datetime import *\ntime1 = datetime.now()'''\ngood = set()\nstring = set()\nLIST = [chr(i) for i in range(97,123)]\nfor i in range(26):\n    if L[i]=='1':\n        good.add(LIST[i])\n\nt = [s[i] not in good for i in range(len(s))]\n\nend = [0]*len(s)\nbadchars = 0\nfront=0; rear=0\nwhile(front<len(s)):\n    while(rear<len(s)):\n        badchars+=t[rear]\n        if badchars>k:\n            badchars-=1\n            break\n        rear+=1\n    end[front]=rear\n    badchars -= t[front]\n    front+=1\n\nfor i in range(len(s)):\n    tempStrHash = 0\n    for j in range(i, end[i]):\n        tempStrHash = (tempStrHash*29+ord(s[j])-96)&1152921504606846975\n        string.add(tempStrHash)\n        \nprint(len(string))\n#print(datetime.now()-time1)\n"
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
