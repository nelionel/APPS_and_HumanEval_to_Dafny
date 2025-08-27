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
        _SRC = "########################################################\n################# Template #############################\nimport sys\nimport math\ndef Int(): return int(input())\ndef Str(): return input()\ndef Ints(): return list(map(int,input().split(\" \")))\ndef int_arr(): return list(map(int,input().strip().split(\" \")))\ndef str_arr(): return list(map(str,input().split(\" \")))\ndef vsInput():\n    sys.stdin = open('input.txt', 'r')\n    sys.stdout = open('output.txt', 'w')\n#########################################################\n#vsInput()\ndef strings(s):\n    n=len(s)\n    count=0\n    for i in range(n//2):\n        if s[i]!=s[n-1-i]:\n            count=1\n            break\n    return count==0\n    \nn=int(input())\ns=input()\npalindrome = \"\"\nfor i in range(n-1):\n    for j in range(i+1,n+1):\n        nextstring = s[i:j]\n        if strings(nextstring) and len(nextstring)>len(palindrome):\n            palindrome=nextstring\nprint(len(palindrome))\nprint(palindrome)\n"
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
