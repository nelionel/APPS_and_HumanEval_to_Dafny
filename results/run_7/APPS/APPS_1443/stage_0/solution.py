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
        _SRC = "n=int(input())\nl=list(map(int,input().split()))\ns=input()\nwater=0\ngrass=0\ncgrass=0\ntime=0\nseen=False\nfor i in range(n):\n    if s[i]==\"G\":\n        dist=l[i]\n        if water>=dist:\n            water-=dist\n            time+=2*dist\n            cgrass+=dist\n        else:\n            dist-=water\n            time+=2*water\n            cgrass+=water\n            water=0\n            time+=3*dist\n            grass+=dist\n    elif s[i]==\"W\":\n        water+=l[i]\n        time+=2*l[i]\n        seen=True\n    else:\n        dist=l[i]\n        if water>=dist:\n            water-=dist\n            time+=2*dist\n        else:\n            dist-=water\n            time+=2*water\n            water=0\n            if cgrass>=dist:\n                cgrass-=dist\n                grass+=dist\n                time+=3*dist\n            else:\n                dist-=cgrass\n                grass+=cgrass\n                time+=3*cgrass\n                cgrass=0\n                if grass>=dist:\n                    grass-=dist\n                    time+=3*dist\n                else:\n                    dist-=grass\n                    time+=3*grass\n                    grass=0\n                    if seen:\n                        time+=4*dist\n                    else:\n                        time+=6*dist\nprint(time)"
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
