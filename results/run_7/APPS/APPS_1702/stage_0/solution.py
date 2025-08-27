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
        _SRC = "n=int(input())\na=[list(map(int,input().split())) for i in range(n)]\nsolved=[0 for i in range(5)]\nscore=[0 for i in range(5)]\nfor i in range(n):\n\tfor j in range(5):\n\t\tsolved[j]+=int(a[i][j]>-1)\nfor k in range(31*n+1):\n\tfor i in range(5):\n\t\ttot=n+k\n\t\tcur=solved[i]\n\t\tif a[0][i]>-1 and a[1][i]>-1 and a[0][i]>a[1][i]:\n\t\t\tcur+=k\n\t\tscore[i]=500\n\t\twhile score[i]<3000 and 2*cur<=tot:\n\t\t\tcur*=2;\n\t\t\tscore[i]+=500\n\tres=[0,0]\n\tfor j in range(2):\n\t\tfor i in range(5):\n\t\t\tif a[j][i]>-1:\n\t\t\t\tres[j]+=score[i]/250*(250-a[j][i])\n\tif res[0]>res[1]:\n\t\tprint(k)\n\t\treturn\nprint(\"-1\")"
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
