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
        _SRC = "#-------------Program--------------\n#----Kuzlyaev-Nikita-Codeforces----\n#-------------Round615-------------\n#----------------------------------\n\nt=int(input())\nfor i in range(t):\n    n=int(input())\n    a=[]\n    for i in range(2,int(n**0.5)+2):\n        if len(a)==2:\n            a.append(n)\n            break        \n        if n%i==0:\n            a.append(i)\n            n//=i\n    a=list(set(a))\n    if len(a)==3 and a.count(1)==0:\n        print('YES')\n        a.sort()\n        print(a[0],a[1],a[2])\n    else:\n        print('NO')\n"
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
